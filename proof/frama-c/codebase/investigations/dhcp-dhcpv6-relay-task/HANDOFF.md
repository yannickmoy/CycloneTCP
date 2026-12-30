# DHCPv6 RelayTask — qualified memory/frame investigation

Reviewed/accepted/certified: **false**. Source-bound worker evidence, not a full Task/Poll certificate. The captured profile enables IPv6/relay/raw sockets and disables RTOS support and TRACE logging.

The original task initializes descriptor socket/mask fields, then repeatedly calls actual Poll and reads live count/stop/flags. In this profile, `osDeleteTask` is a no-op; setting stop clears running but does not leave the loop. The scoped candidate permits counts 0..8, NULL reached sockets, initialized zero flags, writable descriptor outputs and initialized writable event. Stop is initialized/readable; running needs writable storage only when stop is nonzero and need not be initialized. Unused network/interface/context fields are unconstrained. All non-NULL socket, forwarding, nonzero-flag, RTOS and arbitrary lifetime paths remain outside that candidate and unresolved in the original diagnostic.

The fresh Poll candidate preserves invalid NULL/zero-size guards and arbitrary unused pointers. Valid NULL-slot calls need only their socket fields readable/initialized, plus a writable initialized external event when used. It separates the external event only from socket fields, allowing alias to an otherwise unused flag. Poll skips direct writes to NULL-slot flags, but its event writes can change an aliased flag. Task supplies its separate event field. No callback preservation, initialization bridge or successful backend replacement is assumed.

## Formal evidence

5 stable inner/SDK captures, each with 751 installed-share files and 32,376 SDK files. The automatic 15-second baseline is diagnostic and has no SDK fingerprint. There are 19 completed nonempty WP exports and 4 incomplete attempts, 20/20 Eva completions, 102 actual argv, and 39 literal seven-column CSVs/80431 rows. Nonreturning Task entrypoints, Dead successors, From clauses, raw warnings and all goal identities are retained; they are not replaced with normal-return or general dependency claims.

| Schedule | Valid / exported |
|---|---|
| target-original | No completed nonempty export |
| target-scoped | No completed nonempty export |
| poll | No completed nonempty export |
| events | 27/27 |
| false-invariant | 349/350 |
| false-poll | No completed nonempty export |
| missing-target | 21/36 |
| missing-poll | 7/12 |
| proofTask0-modular | 12/12 |
| proofTaskStop-modular | 12/12 |
| proofPollNull-modular | 8/10 |
| proofPollZero-modular | 8/10 |
| proofPollLocal-modular | 11/11 |
| proofPollEvent-modular | 12/12 |
| proofPollAlias-modular | 15/15 |
| proofWaitReadonly-modular | 8/8 |
| proofPollAlias-combined | 317/317 |
| proofTaskStop-combined | 75/95 |
| proofPollNullObject-modular | 9/9 |
| proofPollZeroObject-modular | 9/9 |
| false-results | 16/18 |
| proofPollNullObject-combined | 561/561 |
| proofPollZeroObject-combined | 561/561 |

The independent Task/Poll attempts retain fixed timeouts and missing exports. Proposed Poll guarantees are not successful providers for Task. The actual scalar event/task/mutex helper group exports per-function results separately. The false loop-invariant control distinguishes establishment from preservation; a preserved false invariant is not a valid theorem. Failed/missing false-Poll reports and coupled missing-requirement controls remain nonpositive. Modular and combined fixtures do not establish general API closure. No domain refinement or limit increase was made.

The initial NULL/zero-size Poll callers pass unused address-1 pointers and retain pointer-value/frame goals. Their Dead or incomplete paths are not valid-object caller coverage. A fresh supplement instead passes valid addresses of uninitialized objects under the same early guards and unchanged contracts, with separate independent and combined exports. Its false-result assertions and actual native observed ERROR_INVALID_PARAMETER control are distinct from memory-safety controls. No Task proof or native prefix was repeated.

The independent scalar helper schedule explicitly skips unsupported unaligned-pointer and invalid-function-pointer RTE guards. Combined Poll contexts report `aligned not yet implemented` and missing `userEvent` From specifications. TaskStop additionally retains bodyless forwarding/default-assigns warnings and 20 open exits/frame/variant obligations. Complete exported counts do not close unsupported checks or establish these missing helper effects. Full multiline warning blocks are archived separately.

Finite From contexts retain Unknown rows for scoped Task0, TaskStop, PollEvent and PollAlias. Local Poll has three Valid From rows. The new early-error guard contexts export no selected From rows, which supplies no dependency certificate.

## Native scope

Both original and scoped annotation builds run 36 direct Task children. Each reaches an explicit native-only observer at the sixth Poll entry, after five completed actual polls. The parent requires the shared completion marker and exact entry count. These are 180 actual Poll completions and 216 observed entries per build, **not Task normal returns or termination proofs**. Count 0..8, stop zero/nonzero and event zero/nonzero discriminate state/event writes, initialization order and byte frames. Unused fields are poisoned; only reached fields are initialized. The source Task body is unchanged. The native Poll body differs only by its declared entry-observer call, which supplies no replacement return value.

Separate helper fixtures check 40 actual Poll returns, invalid early guards, local/external events, sparse unused fields and an event/flag alias. Actual Wait accepts readonly zero-event storage. Each build reports 334,490 checks from the independently measured layout. No-op helpers are actual no-RTOS bodies. Forwarding/TCP exclusions abort and supply no successful service.

Candidate-only controls preserve exact first source/function/line for NULL Task, declared client-array overflow, readonly descriptor output, invalid socket handle and readonly external-event writes. The stale RX flag control reaches the named ForwardClient abort boundary after actual Poll; it does not execute or validate downstream forwarding and is not a sanitizer safety witness. No external reachability or new valid-input production defect is claimed.

The valid-object supplement separately checks four actual early returns and thirteen frame/result checks in each original/scoped build, including readonly unused storage. It compiles the unchanged formal unit without the Poll observer. Native fixture objects are pattern-initialized for byte comparisons; only the formal caller fixtures leave unused objects uninitialized. This finite evidence does not close general Poll behavior.

## Provenance and replay

Fresh setup checks 136 body comparisons and 27 matched C/H/private/parsed contract boundaries. Native identity checks remove only the explicitly recorded Poll observer line; raw and restored hashes remain separate. Full source changes are annotation-only. Actual SDK dependencies, strict compiler diagnostics, preprocessing tokens, symbols and libc linkage remain recorded.

The first source generator omitted newly selected raw-socket source/header files and failed; its partial output is preserved. Fresh generation adds those exact files. The first setup passed 23 commands but its final profile command used a stale `quiet/` path; a fresh driver corrects that path and adds a profile-only diagnostic, preserving the original failure. Two inline preparation syntax rejections occurred before file writes and are labeled retrospective notes. No proof/native retry repairs these histories.

The first 31 policy and 15 feature tests pass after captures close. All 21 prior packages remain byte-identical. The related sealed Stop running-flag repair remains pending serialized main integration; Stop is not selected/called here. Current ordinary Start passes Task to a no-RTOS creator that does not invoke it; no ordinary runtime Task coverage is inferred from that source reference.

The supplemental driver `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-task/guard-assets/run_guards.py` accepts `--run/--assets/--out --phase guards`. Driver `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-task/primary-fixed/run_task_fixed.py` accepts fresh `--run/--assets/--out/--phase`. Read-only validator `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-task/final-tools/validate_replay.py` accepts explicit baseline/assets/phase/SDK/output paths, reconstructs actual ordered argv and allows solver-result variance. Historical failed setup is distinguished from a fresh corrected setup. Fixed substantive limits are 120 seconds wall time, 1 second per prover and one analyzer/prover. No primitive or cryptographic analysis is selected.

Validation `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-task/final-validation/summary.json`; source audit `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-task/final-audit/source-audit.json`; result `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/dhcpv6-relay-task/preview-final/result.json`. All unresolved cuts, model limitations and failures remain in the sealed package.
