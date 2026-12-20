# Runtime defects — six authorized fixes applied

The user authorized these implementation changes after the annotation-only
proof attempt. The exact executable diff is [implementation-fixes.patch](implementation-fixes.patch),
against CycloneTCP `28b61194d167b9abc157fdcb62e0adb4c5b36db5`. All other production
changes remain annotations. These are runtime-safety findings, not claims about
exploitability or deployed systems.

## IPv6 don't-fragment setter

`socketSetIpv6DontFragOption` previously returned an uninitialized local `ret`
when IPv6 was enabled and the option length was valid. The option update now
sets `ret = SOCKET_SUCCESS`. Both setting and clearing the flag, and the invalid
length error path, are covered by the native regression. Frama-C now proves the
function without excluding its success path. The earlier Eva counterexample
used valid arguments and validated all four callee preconditions.

## Four timeout conversions

`socketSetTcpKeepIdleOption` and `socketSetTcpKeepIntvlOption` now reject seconds
outside 0..`INT32_MAX / 1000` with `SOCKET_ERROR`/`EINVAL`, before multiplication.
They preserve the previous field value on error.

`socketSetSoSndTimeoOption` and `socketSetSoRcvTimeoOption` reject negative
seconds, microseconds outside 0..999999, and intervals whose integer millisecond
value exceeds `INT32_MAX`. The overflow-free check is
`tv_sec > (INT32_MAX - tv_usec / 1000) / 1000`, evaluated only after validating
the subsecond field. Valid zero/zero still selects `INFINITE_DELAY`; a positive
sub-millisecond interval retains the previous truncation behavior. Rejected
intervals leave the socket timeout unchanged and set `EINVAL`.

This keeps finite timeouts within the signed timer-comparison range and makes
the old signed conversions defined. The contracts no longer require callers
to establish these numeric range bounds. Pointer validity, initialization and
context requirements still apply. The native tests cover signed extremes,
normal values, both sides of the millisecond limit and both option variants.

## TCP option-length overflow

`tcpAddOption` now rejects `length > UINT8_MAX - sizeof(TcpOption)` before
adding the two-byte prefix. Previously lengths 254 and 255 wrapped and could
bypass the capacity check. The new guard returns `ERROR_FAILURE` without
modifying the header. The old payload-length precondition has been removed,
and the nondeterministic Eva harness includes the full 0..255 input range.
The header allocation/separation assumptions remain as documented in the TCP
README. Native tests exercise all 256 lengths at every header offset 5..15,
check the error result and unchanged header on insufficient capacity, and run
with AddressSanitizer and UndefinedBehaviorSanitizer.

## Replay the regression suite

From the CycloneTCP directory, with the pinned sibling Common checkout:

```sh
python3 -m unittest discover -s proof/frama-c/core -p test_runtime_fixes.py
python3 proof/frama-c/core/verify_core.py --functions \
  socketSetIpv6DontFragOption socketSetSoSndTimeoOption socketSetSoRcvTimeoOption \
  socketSetTcpKeepIdleOption socketSetTcpKeepIntvlOption tcpAddOption \
  --out proof/frama-c/core/out-fixed-functions --wall-timeout 180
```

The native suite compiles [test_fixes.c](test_fixes.c) with ASan/UBSan. All four
groups failed against the original implementation and passed after the fixes.
The Frama-C command returns 1 because a six-function subset is not the complete
core; inspect each result and the summary. All six fixed functions passed the
first post-fix proof run with the widened contracts.

The original small `repro_*.c` programs are retained as historical inputs. They
no longer reproduce the defects against the corrected implementation. Use the
previous annotation-only patch to replay the original failures.

## Remaining proof work

Fixing these defects does not complete the entire core proof. Unresolved
functions still require loop/frame contracts, allocation/lifetime invariants,
external-call specifications, or better-supported memory reasoning. Timeouts
and unsupported obligations are not classified as implementation defects.
Current per-function outcomes are in [coverage.json](coverage.json).
