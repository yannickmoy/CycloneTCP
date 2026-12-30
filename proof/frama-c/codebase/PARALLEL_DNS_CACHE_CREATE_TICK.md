# Parallel DNS cache creation and tick investigation

The worker and coordinator investigate `dnsCreateEntry` and `dnsTick` on the captured production bodies. Neither function receives a general API, dependency, ownership or termination certificate. Reviewed, accepted and certified remain false. Main production C/H is unchanged.

The candidate adds contracts only at the two C definitions, retaining the original public header because it precedes the complete `NetContext` type. Creation's guarded first-free behavior requires the first state readable/initialized and the selected slot writable; its full body still includes arbitrary full-table eviction. Tick's guarded inactive behavior requires all states readable/initialized, but no unrelated entry fields; active paths retain their existing unresolved contracts. The historical full schedules announced63/138 goals and timed out at90 seconds without JSON. Selected first-free11/21 and inactive7/16 have zero runtime-check goals and remain incomplete. Fresh coordinator outcomes follow below.

The single refinement changes two dependency clauses. Adding the first state's indirect dependency to slot bytes is a weakening; replacing indirect context by direct context in the returned-pointer clause is a changed guarantee, not a pure weakening. The final finite slot-byte From was Valid, while the returned-pointer From remained Unknown because the actual computation also included indirect context. Finite frame/three-post Valid rows do not resolve that dependency or general callers. Pilot and final schedules are distinct source-bound sets; nine historical overlapping goal-set pairs cannot be summed.

All helper bodies/contracts and installed models remain visible assumptions or separately attempted obligations. Historical Delete36/36, unregister61/64, clock1/1 retain their precise scopes; the clock still lacks assigns. Protocol sends, message allocation/deletion and buffer helpers remain incomplete. Full original targets, affected callers, ordinary callers and the multi-function schedule timed out; the latter is independent WP from source, not a proof loaded from Eva. The historical NBNS Eva context exited125 with a Frama-C builtins_string assertion and exported no CSV. No statuses are inferred from that failure. Removed-state-initialization controls succeeded in selected zero-RTE scopes and are insensitive; false-post controls are separately classified from their actual exports and exits.

Native05 runs actual original/pilot candidate bodies in plain and ASan/UBSan builds. Its relationship to final annotations is separately established by exact preprocessing, not by transferring proof counts. Per view the matrix observes8 free-slot,20 full-table,24 active-eviction,4 inactive,48 timing,23 send,4 select,1 read-only and1 ordinary-caller cases. Nine delegating observers retain real returns; the sole excluded IP backend aborts if reached. Five off-domain controls per view include NULL targets, a one-byte ASan READ4, read-only creation writes and the excluded backend. Actual32MiB retained allocation pressure yields environment-dependent counts: historical returns100/101/100/100 correspond to three OUT_OF_MEMORY codes and mDNS's OUT_OF_RESOURCES mapping of NULL allocation, all followed by FAILED/count3. It does not show successful allocation in the mDNS case or universal persistent allocation failure.

Source and finite observations preserve non-obvious actual behavior: creation clears a borrowed cache slot and can evict referenced/permanent entries by first strict maximum modular age; Tick samples time once, doubles timeout with unsigned wrap before capping, and rereads fields after real sends. Actual mDNS send returns length-adjustment success despite ignored UDP errors. These are local functional observations, not delivery, alias-preservation or ownership guarantees.

Historical native attempts remain preserved: alloc-size strict rejection; missing actual LLMNR constant linkage; an incorrect DNS server-index oracle; and an incorrect uniform resource-error oracle. The final profile enables the actual protocol families, uses no-RTOS and undefined family trace macros evaluating to0. Native dependencies cover actual GCC-M headers, not the entire SDK. The socket_misc sign-compare exception is the only permitted strict warning exception. All751 installed share inputs and tool binaries are captured; this is not a complete OS image.

The sealed152 assets,20 reports,8 input manifests,46 source dependencies,5213 raw artifacts and52714 prior hashes are independently checked. Root source/proposal review preceded the final worker refinement; final asset-map mechanical verification occurred after that run began and is recorded retrospectively. No execution-order claim is strengthened. Each fresh coordinator phase has independent before/after provenance, exact argv/goal identity checks, raw seven-field CSV comparisons and explicit solver/export variance. Thirty-one policy and15 feature tests are required before main recording.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| pilot/independent-create | No JSON; announced 63 | Unavailable |
| pilot/selected-first-free | 11/21 | 0/0 |
| pilot/independent-tick | No JSON; announced 138 | Unavailable |
| pilot/selected-inactive | 7/16 | 0/0 |
| formal/independent-create | No JSON; announced 63 | Unavailable |
| formal/independent-tick | No JSON; announced 138 | Unavailable |
| formal/selected-first-free | 11/21 | 0/0 |
| formal/selected-inactive | 7/16 | 0/0 |
| formal/helper-dnsDeleteEntry | 36/36 | 11/11 |
| formal/helper-udpUnregisterRxCallback | 61/64 | 21/23 |
| formal/helper-osGetSystemTime | 1/1 | 1/1 |
| formal/helper-dnsSendQuery | No JSON; announced 131 | Unavailable |
| formal/helper-dnsSelectNextServer | No JSON; announced 34 | Unavailable |
| formal/helper-mdnsClientSendQuery | 14/39 | 12/31 |
| formal/helper-nbnsSendQuery | 36/91 | 32/66 |
| formal/helper-llmnrSendQuery | 36/93 | 33/71 |
| formal/helper-mdnsCreateMessage | 23/85 | 21/77 |
| formal/helper-mdnsSendMessage | No JSON; announced 75 | Unavailable |
| formal/helper-mdnsDeleteMessage | 4/14 | 2/8 |
| formal/helper-netBufferAt | 25/39 | 13/19 |
| formal/helper-swapInt16 | 2/2 | 0/0 |
| formal/helper-swapInt32 | 2/2 | 0/0 |
| formal/false-create-post | 0/4 | 0/0 |
| formal/false-tick-post | 0/1 | 0/0 |
| formal/missing-state-first | 11/21 | 0/0 |
| formal/missing-state-tick | 7/16 | 0/0 |
| formal/fixture-callers | 11/21 | 7/8 |
| formal/general-create | No JSON; announced 40 | Unavailable |
| formal/general-tick | No JSON; announced 120 | Unavailable |
| formal/affected-caller-requirements | No JSON; announced 146 | Unavailable |
| formal/ordinary-callers | No JSON; announced 602 | Unavailable |
| formal/combined-target-helpers | No JSON; announced 302 | Unavailable |

Selected first-free/inactive behaviors have zero runtime checks and remain incomplete. C-only placement retains the original public header; full targets/helpers/callers remain open. Pilot/final goal overlaps are not additive. Native uses pilot annotations with separate final preprocessing identity; allocation observations are environmental.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}

Native allocation-failure count variance (environment-dependent): {"early": {"coordinator_retained": 19682, "fresh_protocol_rows": [["0", "100", "3", "3"], ["1", "101", "3", "3"], ["2", "100", "3", "3"], ["3", "100", "3", "3"]], "limit_bytes": 33554432, "qualification": "Real retained allocation pressure; environmental counts/return rows do not prove universal subsequent failure.", "worker_retained": 19682}, "original": {"coordinator_retained": 19682, "fresh_protocol_rows": [["0", "100", "3", "3"], ["1", "101", "3", "3"], ["2", "100", "3", "3"], ["3", "100", "3", "3"]], "limit_bytes": 33554432, "qualification": "Real retained allocation pressure; environmental counts/return rows do not prove universal subsequent failure.", "worker_retained": 19682}}

Reader qualification: one generated configuration header relocates its absolute include to a byte-identical included file. Original failed validation and all raw phases remain retained; only the reader was adapted. Both false-post controls have source-bound invalid alarms and nonbottom target exits. Native control3 has a source-bound READ4 state fault but no allocation-region geometry; read-only memset faults report WRITE SEGV without an access width.

Raw CSV qualification: {"builtin_directory_pairs": 826, "by_function": {"autoIpChangeState": 708, "ethUpdateErrorStats": 118}, "paired_files": 59, "qualification": "Only generated builtin directory names differ; other six fields and multiplicity match. Goals, statuses, warnings and CSV presence match. Considered-valid declaration rows are not new proofs. Full targets and selected zero-RTE behaviors remain incomplete; separate source-bound receipt verifies two reached false-post target exits and ten native controls."}
