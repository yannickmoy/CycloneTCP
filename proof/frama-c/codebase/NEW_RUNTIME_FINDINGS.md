# Runtime errors found while reviewing newly compilable files

**These are the historical findings before the authorized fixes.** All three
changes are now applied; see [RUNTIME_FIXES.md](RUNTIME_FIXES.md) for the fresh
proof results and native regression command. The reproduction command below is
for the pre-fix checkout (`c4d374d1`), where the original bodies and proof profile
remain available. It is expected not to reproduce the defects on the fixed code.

These findings prevent a blanket absence-of-runtime-errors claim for the new
compilation scope at that recorded stage. Production executable code had not been
changed. Contracts
must not exclude ordinary valid inputs merely to hide these failures.

The local diagnostic harnesses extract the exact function definitions from the
production source and use the real project headers. They are function-level
reproductions, not complete application executions. The HTTP harness supplies a
trivial `httpClientAddHeaderField` implementation; the overflow happens before
that call. Raw initial evidence is in ignored `out-runtime-findings/`.
Replay the exact-body reproductions from CycloneTCP using a new output directory:

```sh
python3 proof/frama-c/codebase/reproduce_runtime_findings.py \
  --out proof/frama-c/codebase/out-runtime-reproduction
```

The command records extracted source hashes, build/run logs, and checks for the
expected sanitizer or format diagnostic. It does not modify production sources.

## `mibTestAndIncSpinLock`: signed overflow

File: `mibs/mib_common.c`.

With `*spinLock == value == INT32_MAX` and `commit == TRUE`, `(*spinLock)++`
overflows a signed 32-bit integer. The subsequent test for a negative result
cannot repair the preceding undefined operation. This maximum value is explicitly
part of the documented wrap-to-zero behavior.

GCC UBSan reports:

```text
runtime error: signed integer overflow: 2147483647 + 1 cannot be represented in type 'int'
```

Suggested change for the specified nonnegative counter domain: test for
`INT32_MAX` before incrementing, set the counter to zero in that case, and
increment only in the other case. Retain the existing comparison and commit
checks. An upper-bound precondition excluding `INT32_MAX` would omit a normal
API case and is not an adequate fix.

## `httpClientSetContentLength`: format/profile mismatch and 64-bit overflow

File: `http/http_client.c`.

The local buffer is `char_t temp[11]`. On native 64-bit Linux, `PRIuSIZE` is `"zu"`
and `SIZE_MAX` needs 20 decimal digits plus the null terminator. With a valid
context in `HTTP_REQ_STATE_FORMAT_HEADER`, AddressSanitizer reports a 21-byte
write into the 11-byte stack buffer.

The existing proof configuration suppresses `__linux__` and `__FreeBSD__` to
select the embedded/no-RTOS environment, while its machine model remains
`x86_64`. In that configuration, `Common/compiler_port.h` selects `PRIuSIZE "u"`.
GCC reports that `%u` expects `unsigned int`, but the argument is 64-bit `size_t`.
The extracted harness does not trigger an ASan buffer report in that profile;
that is **not** evidence that the mismatched variadic call is valid C. Frama-C's
variadic typing warning is also relevant to this call. Unrelated setters in the
same translation unit do not execute the formatter.

Suggested production change: size the decimal buffer for the target's full
`size_t` range, for example `3 * sizeof(size_t) + 1` on the supported eight-bit-byte
targets, or a bound based on `sizeof(size_t) * CHAR_BIT`, and use the correct
size-specific format specifier. A bounded formatting call also needs explicit
handling of truncation. Separately, choose a consistent machine/compiler/libc
profile for verification of formatting functions (32-bit embedded ABI, or a
64-bit profile with matching format macros). Do not globally redefine platform
macros merely to suppress a proof warning.

## `snmpDecodeInt32`: left shift of a negative value

File: `snmp/snmp_agent_message.c`.

For the valid one-byte two's-complement encoding `{ 0xFF }` (the value -1), the
function initializes `*value` to -1 and then evaluates `*value <<= 8`.
Left-shifting a negative signed value is undefined in C11.

GCC UBSan reports:

```text
runtime error: left shift of negative value -1
```

Suggested change: accumulate bits in `uint32_t`, with explicit unsigned sign
extension and the intended validation of encoding length. Convert the final bit
pattern to the signed result with a representable arithmetic expression, or
with a carefully specified representation conversion for the supported targets.
For example, the high-bit case can use `-1 - (int32_t)(UINT32_MAX - bits)`; its
cast operand is representable. Restricting the contract to positive encodings
would remove required decoder behavior and is not an adequate proof.

The unsigned decoders are being verified separately; unsigned shifts have
different C semantics. Their runtime-safety proofs do not establish that
oversized encodings are rejected or that decoded values satisfy protocol bounds.
