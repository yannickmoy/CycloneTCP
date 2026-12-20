# First TCP core runtime-safety proof batch

Current runner defaults: `--string-model local-no-non-escaping --eva-before-wp`.
The [new replay policy](../codebase/EVA_LOCAL_REPLAY.md) separates independent full-contract WP
results from generated-entry Eva/WP results. Use `--string-model standard
--no-eva-before-wp` to request historical settings.

This began with six TCP helper proofs. The later [core continuation](../core/README.md)
applies the authorized TCP option-length fix and extends the nondeterministic
option-append domain to all lengths 0..255. Production types and function bodies
are analyzed directly. This is **not a proof of the complete TCP core or callers**.
The original `recorded-results.json` and the table below remain historical; current
results are recorded in the core continuation.

## Replay

Use CycloneTCP revision `28b61194d167b9abc157fdcb62e0adb4c5b36db5` plus this
patch, with a clean sibling `Common` checkout at
`83ff49c7ae34bc1a55aaec05e77e764015a0ace9`. Tools used: Frama-C 33.0 (Arsenic),
Why3 1.8.2, Alt-Ergo 2.4.3, Z3 4.13.3, and GCC 14.2.0. See the parent
[README](../README.md) for installing/detecting the provers.

From the CycloneTCP directory:

```sh
python3 proof/frama-c/tcp/verify_tcp.py --timeout 5 --smoke
python3 -m unittest discover -s proof/frama-c -p 'test_verify.py'
python3 -m unittest discover -s proof/frama-c/tcp -p 'test_verify_tcp.py'
```

The runner creates `tcp/out/`, checks production tokens and native preprocessing
against upstream plus the pinned authorized fixes, verifies the packed layouts and C11 syntax, and runs all six
analyses. It writes `summary.json` only if every selected function passes.
`--functions tcpGetOption` selects a subset; its summary explicitly marks the
batch incomplete. `--common PATH` and `--out PATH` override the default paths.
No proof result is reused from a previous run. A local Why3 configuration is
generated in the output directory; the user's Why3 configuration is untouched.

Each `*.command.txt` contains the exact Frama-C invocation for manual replay.
Run it from the CycloneTCP directory with the provers on `PATH`. To inspect
interactively, use the same arguments with `frama-c-gui` in place of `frama-c`
in an environment with the Frama-C GUI installed. The WP runs produce JSON
reports; the Eva runs produce tab-separated property reports (`*.csv`). Both
produce full logs. The recorded run is described in `recorded-results.json`.

## Historical coverage and current assumptions

The configuration enables TCP, IPv4, window scaling, SACK, and congestion
control; it disables RTOS support and tracing. The machine model is `x86_64`.
The SACK array has four entries, and the maximum TCP header size is 60 bytes.
Other configurations and machine models have not been verified.

| Function | Engine | Checked obligations/properties | Runtime-safety subset |
|---|---|---:|---:|
| `tcpIsPortInUse` | WP | 45 | 15 |
| `tcpComputeWindowScaleFactor` | WP | 16 | 7 |
| `tcpIsDuplicateAck` | WP | 32 | 23 |
| `tcpGetOption` | Eva | 42 target properties | 36 |
| `tcpAddOption` | Eva | 39 target properties | 27 |
| `tcpUpdateSackBlocks` | Eva | 74 target properties | 62 |

The table records the original annotation-only run. After the fix, option append
has 38 target properties and still 27 RTE properties, with lengths 254/255 included.

WP subgoals and Eva properties are different counting units. The WP table
excludes smoke diagnostics and Frama-C's extra terminating/unreachable goals.
All three WP runs discharge the generated obligations, including frame and
loop-variant obligations. Smoke checks are diagnostics against inconsistent
assumptions, not a proof of their satisfiability.

Eva discharges every generated RTE property and the reached preconditions,
postconditions, and loop invariants in the selected function and its harness.
Its run reaches every statement in those two functions. **Eva does not prove
the ACSL frame clauses or termination**; the general behavior can therefore
remain unvalidated in the Report plug-in. No completeness claim is made for
the contracts of the Eva functions. Unselected functions appear as unreachable
in their reports and are not counted as verified.

The explicit RTE pass makes Eva's summary say that alarms were *generated*,
even on successful runs. These are proof obligations, not outstanding errors:
their individual statuses must all be `Valid`. The runner rejects unknown,
partially proved, assumed, or dead safety properties, missing expected RTE
counts, missing caller checks, diagnostic alarms, and incomplete statement
coverage. It also checks input hashes before and after each batch.

The caller obligations are substantive:

- Port lookup requires initialized socket-table type fields and initialized
  local ports for stream sockets. It also proves the stated lookup equivalence.
- Receive-window scaling requires a writable socket and an initialized
  `rxBufferSize`. Its defined integer narrowing/wrapping behavior is retained;
  a protocol limit on the resulting scale is not proved.
- Duplicate-ACK detection requires readable, initialized header fields and
  the socket fields it reads, a live-or-null retransmission queue pointer,
  and `sndWndShift <= 14`.
- Option lookup requires an initialized fixed header and readable initialized
  option bytes through `dataOffset * 4`. Offsets below five are included and
  return no option. The harness allocates exactly the indicated header size
  for offsets 5–15, or 20 bytes for offsets 0–4. Every byte and option kind is
  arbitrary. The `split i` annotation partitions the bounded option index; it
  adds no assumption and changes no C execution.
- Option append requires a writable 60-byte header allocation, an initial
  offset 5–15, payload length 0–255, and a readable initialized source disjoint
  from the header when a nonempty copy can occur. The harness allocates exactly
  the payload length for that case and uses NULL otherwise. Header bytes,
  payload bytes, and option kind are arbitrary. All offsets and lengths in
  these ranges are included.
- SACK update requires a writable socket, separate initialized edge objects,
  initialized `rcvNxt`, a count 0–4, and all four initialized SACK blocks.
  The harness gives all read sequence-number fields their full 32-bit ranges
  and all counts 0–4; unread socket fields are zero. No ordering or nonoverlap
  assumption is imposed on the input blocks. The full-array initialization
  requirement accommodates copies of inactive entries and the library model.

The Eva results are scoped to these harness allocation/separation arrangements.
They are not modular WP proofs for every possible memory arrangement satisfying
the contracts. No caller analysis establishes that the deployed stack satisfies
these preconditions. Concurrent accesses, hardware faults, resource exhaustion
policy, RFC correctness, liveness, timing, and cryptographic behavior are outside
this batch. Defined unsigned wrap and implementation-defined signed conversions
are not classified as runtime errors by these checks.

## Models and remaining proof work

WP uses its ordinary typed memory model. In this Frama-C version, whole-struct
initialization predicates on the flexible TCP header trigger an internal
duplicate-definition error. Duplicate-ACK contracts therefore specify validity
and initialization of the individual fields, including ACSL bitfield locations.

For the option helpers, WP's byte/structure casts and flexible-array validity
remain unresolved. The experimental Bytes model rejects their bitfields. SACK
updates also leave WP obligations about `memmove` and initialization unresolved
(154/165 goals with the byte model in an exploratory run). These unsuccessful
attempts are not counted as proofs. No unsafe `Typed+cast` model, replacement
TCP type, assumed assertion, or replacement TCP implementation is used.

Eva's byte-level memory analysis handles these operations. `fresh` allocation
modeling preserves distinct allocated objects and their exact sizes across
the partitioned harness calls; the default allocation abstraction merged sizes
and caused unknown obligations. `Frama_C_interval*` and `Frama_C_make_unknown`
are Frama-C's nondeterministic modeling facilities, not random tests or samples.

The trusted boundary includes Frama-C, its RTE generator, WP/Eva memory models,
the provers, the selected C machine model, and Frama-C's standard-library
specifications/builtins for `malloc`, `free`, `memcpy`, and `memmove`.
Their call preconditions are checked. Library implementations are not proved
here. Eva reports that the library's logical `memcmp` postcondition is not
interpreted; its memory-copy builtin supplies the operation's semantics.

WP reports that general alignment and indirect-function-call RTE guards are
unsupported. The WP targets contain no indirect calls or byte-overlay casts.
Socket/context pointers must designate properly aligned objects. Packet types
are packed: GCC layout checks establish alignment one, header size 20, options
offset 20, option size two, and SACK block size eight. The Eva runs additionally
validate generated pointer-alignment properties. Frama-C's `_Alignof` query on
a structure containing bitfields emits a tool warning, so that one static
assertion is checked by GCC only; size/offset assertions remain in the harness.

## Authorized option-length fix applied

The original implementation added the two-byte prefix in `uint8_t` before the
capacity check, so payload lengths 254/255 wrapped. The former ASan counterexample
is retained as `repro_option_length.c`, but the corrected implementation now
returns `ERROR_FAILURE` before addition and leaves the header unchanged.
The numeric length precondition was removed and the Eva harness includes 0..255.
See [core findings and regression commands](../core/FINDINGS.md) for all six
applied fixes and the ASan/UBSan boundary suite. The earlier negative result is
replayable with the retained annotation-only patch, not with corrected sources.
