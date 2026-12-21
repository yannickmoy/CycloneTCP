# Three authorized runtime fixes and targeted proof replay

All three fixes from [NEW_RUNTIME_FINDINGS.md](NEW_RUNTIME_FINDINGS.md) are applied.
The fresh Eva-then-independent-WP replay proves two functions; the HTTP function
remains unresolved. Native ASan/UBSan regressions pass for all three fixes.

| Function | Change | Independent WP result |
| --- | --- | --- |
| `mibTestAndIncSpinLock` | Test the maximum before incrementing; retain the old normalization of negative counters to zero | **Proved: 40 obligations, 17 RTE subgoals** |
| `snmpDecodeInt32` | Accumulate in `uint32_t`, then convert using a representable signed expression | **Proved: 71 obligations, 27 RTE subgoals** |
| `httpClientSetContentLength` | Allocate `sizeof(size_t) * CHAR_BIT + 1` bytes; select the matching Linux 64-bit printf ABI in its proof profile | **Unresolved: 120-second wall limit; model/contract gaps remain** |

[The source-bound result record](runtime-fix-results.json) includes the complete
three-function run, input/dependency hashes, native regression records and
infrastructure test counts. The two successes are full-contract WP results
independent of Eva's generated entry context. No extra contextual success was
accepted for HTTP. Older 102-function and earlier proof records remain historical;
their targets were not all recertified by this targeted run.

## Implementation and contract details

The spin-lock contract allows the full `int32_t` domain, including `INT32_MAX`.
It proves wrap-to-zero, ordinary increment, preservation when not committed or
when the supplied value does not match, and the corresponding return codes.
The new test also preserves the previous defined behavior for negative values.

The signed decoder performs every shift on the unsigned accumulator. In the
negative conversion branch, `UINT32_MAX - bits` is at most `INT32_MAX`, so the
cast is representable and `-1 - (int32_t)(UINT32_MAX - bits)` includes `INT32_MIN`
without signed overflow. The contract does not exclude negative encodings and
allows the output to overlap the input: the result is written only after all
input bytes have been read.

No new encoding-length rejection was added. Nonempty oversized inputs retain
low-32-bit accumulation, matching the existing unsigned decoder convention; the
proof is not a claim that arbitrary oversized encodings are valid ASN.1 or that
this is a complete functional decoder specification. Boundary/reference tests
check the numerical results separately.

The HTTP buffer reserves at least one decimal digit per value bit plus the null
terminator. This conservative bound works independently of eight-bit bytes and
covers every `size_t` value. It is 65 bytes in the selected x86_64 profile and 33
bytes for a 32-bit `size_t` with eight-bit bytes. The existing `PRIuSIZE` macro is
retained for the supported compiler/libc ports; no generic platform format macro
is redefined in production code.

The previous artificial profile suppressed `__linux__` while using 64-bit
`size_t`, causing Common to select `%u`. The codebase runner now explicitly selects
`__linux__=1` for `http/http_client.c`, matching its x86_64 machine model and `%zu`.
The existing `USE_NO_RTOS` configuration still selects Common's real no-RTOS port.
Other translation-unit profiles are unchanged. This ABI choice is recorded in
the generated native/Frama-C commands and covered by a regression test.

## Why HTTP is not yet a proof

The final attempt uses `Bytes` and inlines the real `httpClientAddHeaderField`,
`httpClientParseConnectionField`, `httpClientParseTransferEncodingField` and
`httpClientParseContentLengthField`. It assumes no invented callee contracts or
replacement implementations. The local string model is unchanged.

The generated `%zu` formatter specification has an unbounded output frame:

```c
assigns \result, *(s + (0 ..));
```

It supplies no bound or postcondition establishing the initialized, terminated
decimal output needed by subsequent string operations. The inlined parsing paths
also need loop contracts and information about parsing results; `strtoul`'s model
alone does not complete this proof. A separate Qed-only diagnostic generated all
551 obligations, proving 371 and leaving 180 unknown. It also reports missing
frame information and a memory-model separation hypothesis involving `__fc_errno`.
These diagnostics are not a certificate and have not been accepted by weakening
the warning gates. The production HTTP annotation intentionally leaves the
formatting-path frame unspecified; its entry and error-case contracts are partial.

The full prover portfolio attempt reached its 120-second wall limit, and the
separate contextual Eva/WP attempt was blocked. A passing sanitizer run does not
replace the missing full-contract proof.

## Reproduce the proofs and inspect HTTP

From the CycloneTCP root, with the recorded dependencies and tools:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase \
  --selection-file proof/frama-c/codebase/runtime-fix-selection.json \
  --individual --string-model local-no-non-escaping --eva-before-wp \
  --jobs 2 --prover-jobs 1 --timeout 5 --wall-timeout 120 \
  --eva-timeout 10 --context-wp-timeout 15 \
  --out proof/frama-c/codebase/out-runtime-fix-replay
```

Use a new output directory. Exit 1 is expected while HTTP remains unresolved.
To run only the two proved functions, replace the `--selection-file` option with
`--functions mibTestAndIncSpinLock snmpDecodeInt32` and use another output directory.

After the three-function replay, open its exact HTTP proof setup with:

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-runtime-fix-replay/http__http_client.c/httpClientSetContentLength/command.txt
```

The recorded tools are Frama-C 33.0 (Arsenic), GCC 14.2.0, Why3 1.8.2, Alt-Ergo
2.4.3, Z3 4.13.3 and CVC5 1.2.1, with Qed and the existing TIP strategies.
The existing alignment/indirect-call limitations and trusted library-model
boundary still apply. The selected configuration is not every target ABI or RTOS.

## Native regression tests and patch

```sh
python3 proof/frama-c/codebase/check_runtime_fixes.py \
  --out proof/frama-c/codebase/out-runtime-fix-native-replay
```

The script extracts the current function bodies and uses the real project headers.
For HTTP it includes the actual header builder and all three parsers, with no
callee stubs. It checks full `Content-Length` strings, parsed body lengths, exact
buffer fit, insufficient room, invalid states, null context and chunked-encoding
behavior, including `SIZE_MAX`. GCC format mismatches are compilation errors.

The decoder tests cover all one- and two-byte encodings, signed 32-bit boundaries,
16,000 deterministic longer examples, invalid parameters and input/output overlap.
Spin-lock tests cover matching/mismatching values, commit/test phases, both signed
extremes and the wrap boundary. All three ASan/UBSan executables pass. All **91**
infrastructure tests pass (15 shared, 11 TCP, 37 core, 28 codebase).

[runtime-fixes-with-contracts.patch](runtime-fixes-with-contracts.patch) contains
the three production changes and their annotations against checkout
`c4d374d1` (the full revision is in the result record).
[runtime-fixes.patch](runtime-fixes.patch) contains only the executable fixes
against the pinned upstream baseline, for the integrity checker. Do not apply both
patches or reapply them to this already modified working tree. The runner changes,
target manifest, regression script and proof records are separate versionable files.

The checker pins the new executable patch by SHA-256. It also pins the two existing
user-supplied filesystem configuration headers, which are now tracked but did not
exist in the original upstream baseline. No general exemption for new C/header
files was added. All three profiles passed syntax/parsing and native preprocessing
comparison with the authorized baseline, and the proof input set/hashes were
rechecked before publishing results. Raw outputs remain in ignored `out*` directories.
