# Parallel DHCP server tick and binding selection

The coordinator replayed `dhcpServerTick` and `dhcpServerCreateBinding`, their actual volatile clock helper, modular callers, native comparisons and isolated label/membership controls. Both targets remain reviewed=false, accepted=false and certified=false. Exact fresh outcomes follow below; valid downstream goals do not discharge open invariant cuts.

Tick permits NULL without storage or clock assumptions. Non-NULL requires readable initialized lease/state fields, timestamps only for COMMITTED/DECLINED entries, writable COMMITTED state fields and wholly writable DECLINED bindings. No running, interface, lease-range or unused payload initialization is assumed. The candidate describes transitions for one existential uint32 clock sample, without equating it to entry/exit ticks. Actual unsigned multiplication/subtraction is retained, including wraparound; this is not absolute elapsed-time correctness.

CreateBinding requires only the reached state prefix through the first NONE. Reserved timestamps are required when at least two reserved entries are reached; a singleton timestamp and the tail after first NONE may remain uninitialized. First NONE has precedence; otherwise selection maximizes unsigned age with first-index ties, or returns NULL for an all-busy table. The no-NONE domain requires all reserved entries writable, explicitly over-restricting later equal-timestamp entries that always lose. No blanket separation or unrelated field initialization is added.

Worker independent results were Tick 62/77 (RTE20/24), CreateBinding61/78 (RTE26/30), clock2/2 and arithmetic2/2. Target gaps include local/loop initialization, pointer and memory access, frames, memset validity and functional posts. All seven CreateBinding functional posts remain open. Clock/arithmetic console totals include extra termination/unreachable results; only exported goals are counted. The false unwrapped mathematical-product assertion remains unproved.

Actual-body Eva verifies finite Tick dependencies but does not close general caller contracts. CreateBinding returned-pointer dependencies remain Unknown. Singleton/tie/combined callers reach an Invalid membership post and prune successors; their Dead rows are excluded from positive coverage. In the isolated loop-free membership control, WP originally proves9/9, the false pointer post is0/1, native passes1024 checks and a deliberate false assertion aborts. Eva accepts the exact returned pointer and direct old-state predicates but rejects an existential old candidate-predicate post. Explicit nested labels do not resolve it. This is an analysis discrepancy, not a production defect or repaired model; control results never replace target goals.

Original and candidate native builds each perform614430 assertions,65542 Tick calls and139269 CreateBinding calls, with full byte frames, guarded partial initialization, read-only allowed cases, unsigned boundaries and tie/selection cases. Six invalid-domain sanitizer controls fail. Actual volatile clock code is linked and runs; unused protocol functions are discarded by ordinary section collection. Native success is finite evidence and sanitizers alone do not prove initialization safety.

Defined unsigned observations include lease536870912 multiplying to zero milliseconds, and clock0/timestamp1 giving ageUINT32_MAX. Init's configured lease clamp does not establish a global lifetime invariant. These observations and excluded-storage controls carry no external reachability claim. General netTick, ParseDiscover/ParseRequest and attachment-lifetime callers remain open.

The full measured profile, six source/header token identities, exact C/H/private contracts and zero residual clock statement contracts are checked. Raw preprocessor outputs differ in two loop indentations; raw byte-equality flags remain false, while token and whitespace-normalized text are equal. Historical four common C/H annotation differences are preserved and fresh selected property rows compared. Typed byte-pointer casts, unsupported alignment/function-pointer checks and approved memset model limitations remain explicit. No installed model or production executable code changed.

Earlier failed generator parsing, conflicting header defaults, interrupted complete01, malformed clock control, rejected multi-stage membership selector and failed byte-equality audit remain historical diagnostics. The early parse02 wrapper lacks a separately archived exact body; its hash, actual command and source snapshot do not retroactively restore it. Fresh replay uses the final corrected entrypoints only. Complete installed-share capture covers751 files and selected executable resolutions, not a complete OS/runtime image. All31 policy and15 feature tests pass after import.

See the [worker handoff](parallel-dhcp-server-binding/WORKER_HANDOFF.md), [coordinator audit](parallel-dhcp-server-binding/coordinator-review.json) and [machine record](parallel-dhcp-server-binding-results.json). Portable final replay uses `run_binding.py`, `run_native.py`, `run_label_control.py` and `run_membership_control_final.py` with matching baseline inputs, fresh outputs, `--proof` pointing to the fresh primary run and the complete-share wrapper. Historical audit scripts inspect worker chronology and are not portable coordinator recorders.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| complete/false-separation | 0/1 | 0/0 |
| complete/missing | 25/34 | 0/0 |
| complete/proofTickCommitted | 8/9 | 0/0 |
| complete/independent-dhcpServerTick | 62/77 | 20/24 |
| complete/proofTickIdle | 9/9 | 0/0 |
| complete/proofBusy | 6/7 | 0/0 |
| complete/dhcpServerTick-false-post | 0/1 | 0/0 |
| complete/proofOneReserved | 5/7 | 0/0 |
| complete/clock-helper | 2/2 | 1/1 |
| complete/proofFirstNone | 8/8 | 0/0 |
| complete/proofTickThenCreate | 10/13 | 0/0 |
| complete/proofTickDeclined | 8/9 | 0/0 |
| complete/proofTickNull | 9/9 | 0/0 |
| complete/false-unwrapped | 0/1 | 0/0 |
| complete/dhcpServerCreateBinding-false-post | 0/1 | 0/0 |
| complete/clock-false-post | 0/1 | 0/0 |
| complete/arithmetic | 2/2 | 0/0 |
| complete/proofTies | 5/7 | 0/0 |
| complete/independent-dhcpServerCreateBinding | 61/78 | 26/30 |
| label/implicit-proofReservedThenNone | 8/8 | 0/0 |
| label/explicit-proofReservedThenNone | 8/8 | 0/0 |
| label/explicit-labelTransition | 4/4 | 1/1 |
| label/implicit-labelTransition | 4/4 | 1/1 |
| membership/implicit-falsePointerTransition | 0/1 | 0/0 |
| membership/implicit-labelPointerTransition | 9/9 | 2/2 |

Only exported JSON schedules count as proof evidence; Clock/arithmetic console terminating/unreachable extras are recorded separately.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}
