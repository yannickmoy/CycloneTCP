> Historical annotation-only snapshot. This does not describe the corrected working tree. Replay it with the retained `cyclonetcp-http-core-frama-c.patch`; current documentation is in [the core README](../../README.md).

# Implementation blockers and proposed changes — unapplied

The findings below are separate from solver timeouts or missing-contract
failures. Production implementation changes are prohibited by the task, so
these fixes are recommendations only. These are local proof findings, not
claims about exploitability or deployed systems.

## IPv6 don't-fragment setter returns an uninitialized value

Function: `socketSetIpv6DontFragOption`, `core/bsd_socket_options.c`.
With IPv6 enabled and `optlen >= sizeof(int_t)`, the function changes the
socket option but never assigns its local `ret` before returning it. Both
nonzero and zero option values reach this path. Valid, initialized, separated
arguments satisfy the added preconditions and still trigger the error.

The positive WP run retains the unresolved return-initialization obligations.
Eva on [repro_ipv6_dontfrag.c](repro_ipv6_dontfrag.c) independently reports a
sure uninitialized-value alarm while validating all four callee preconditions.
This prevents a complete annotation-only runtime-safety proof for the selected
profile. Excluding the success path with a precondition would hide the defect.

Suggested change: add `ret = SOCKET_SUCCESS;` after updating the option in the
successful length-check branch, matching the neighboring option setters.
Do not initialize `ret` to success at entry if that would obscure future
missing error assignments. No suggested change has been applied.

Replay from CycloneTCP (Frama-C may return 0 despite the alarm; read the report):

```sh
mkdir -p proof/frama-c/core/out-regression
frama-c -machdep x86_64 \
  -cpp-extra-args='-D__GNUC__=14 -U__linux__ -U__FreeBSD__ -I../Common -I. -Iproof/frama-c/core/config -Iproof/frama-c/config -include ../Common/error.h -include strings.h' \
  core/bsd_socket_options.c core/bsd_socket_misc.c \
  proof/frama-c/core/repro_ipv6_dontfrag.c \
  -eva -main main -report \
  -report-csv proof/frama-c/core/out-regression/ipv6-dontfrag.csv
```

## Timeout conversion can overflow signed arithmetic

Functions: `socketSetTcpKeepIdleOption`, `socketSetTcpKeepIntvlOption`,
`socketSetSoSndTimeoOption`, and `socketSetSoRcvTimeoOption`, all in
`core/bsd_socket_options.c`.

The keep-alive setters evaluate `*optval * 1000` in signed `int_t` arithmetic.
The API does not check the numeric range before the multiplication. The
[UBSan reproducer](repro_timeout_overflow.c) passes `INT32_MAX` with a valid
pointer and length and reports signed integer overflow. This deliberately
violates the new range precondition; the conditional positive proof therefore
does not establish safety for arbitrary caller-supplied values.

The send/receive timeout setters similarly compute
`tv_sec * 1000 + tv_usec / 1000` in signed arithmetic. Their contracts require
nonnegative seconds, microseconds in 0..999999, and the mathematical total
at most `INT32_MAX`. Keep-alive contracts require seconds in
0..`INT32_MAX / 1000`. These requirements suffice for the selected proofs,
but the public option dispatchers have not been proved to enforce them.
The concrete sanitizer execution covers the keep-idle setter; the other
three cases are established by inspecting the same arithmetic, not separate
sanitizer executions.

Suggested change: validate the accepted time domain before arithmetic and
return an appropriate error for out-of-range values. Alternatively compute
in a wider unsigned type after rejecting negative input, then range-check
before converting. Preserve the documented special zero-timeout behavior.
The accepted maximum should be chosen consistently with the timer API and
infinite-delay sentinel. No implementation change has been applied.

```sh
mkdir -p proof/frama-c/core/out-regression
gcc -std=c11 -g -O1 -fsanitize=undefined -fno-sanitize-recover=all \
  -ffunction-sections -fdata-sections -U__linux__ -U__FreeBSD__ \
  -I../Common -I. -Iproof/frama-c/core/config -Iproof/frama-c/config \
  core/bsd_socket_options.c core/bsd_socket_misc.c \
  proof/frama-c/core/repro_timeout_overflow.c -Wl,--gc-sections \
  -o proof/frama-c/core/out-regression/repro_timeout_overflow
proof/frama-c/core/out-regression/repro_timeout_overflow
```

The expected outcome is a nonzero exit with a signed-overflow diagnostic.

## Previously recorded TCP option-length overflow

`tcpAddOption` accepts an 8-bit payload length but adds the option header in
that same width. Lengths 254 and 255 wrap before the capacity check. The
existing proof contract bounds payload length by 253; the earlier negative
reproducer demonstrates an out-of-bounds write for length 254. See the
[TCP findings and replay](../tcp/README.md). The suggested length check remains
unapplied. The expanded core proof does not remove this limitation.

## Remaining proof work

Unresolved audit reports also expose missing entry/loop/frame contracts,
unsupported or insufficient pointer models, unproved allocation/lifetime
invariants, missing specifications for external calls, and wall-clock limits.
These are proof blockers, not confirmed implementation defects. Packet queues,
TCP state-machine transitions and timers, multicast state, buffer management,
network initialization, and hardware/callback interactions require further
contracts and compositional analysis. All functions remain in the coverage
report, including these failures.
