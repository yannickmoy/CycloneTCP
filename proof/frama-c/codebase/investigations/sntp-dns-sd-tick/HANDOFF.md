# DNS-SD Tick: bounded source-bound investigation

This package investigates `dns_sd/dns_sd_responder.c:dnsSdResponderTick:1` on the repaired private snapshot. It makes no general-function proof, acceptance, network-delivery, asynchronous timing, or randomness-quality claim. The actual enabled profile, no-RTOS backend, standard libc contracts, Typed memory model and original helper contracts remain explicit dependencies. Review/acceptance/certification flags remain false.

The candidate is intentionally incomplete for general memory safety. NULL returns before fields; a nonNULL object requires only reached prefix fields, and the actual volatile clock is read before the count even for an empty list. Quiet behavior is a guarded, overlapping behavior assumption rather than a global input restriction. Reached first-byte/name/state/running/conflict fields are guarded; whole slots, inactive pointees, callback preservation, stable lists and successful allocators are not assumed. General active-path storage, frames, callback lifetime and helper obligations remain open.

Actual Tick caches its interface and one clock sample, rereads count and list each iteration, and invokes real ChangeState, ChangeInstanceName, SendProbe and SendAnnouncement bodies. Later clock samples may differ. Callbacks can truncate or grow the count, redirect the list, change context.interface or invalidate storage. Unsigned time/count arithmetic and the live announcement-count test are preserved. Tick ignores actual send errors. Native observations of progress after an error do not imply successful delivery.

Independent helper, selected behavior, full-target, ordinary-caller, finite Eva/From and finite Eva-then-WP schedules are kept separate. Exact four-part goal identities and overlapping schedules are recorded without summing them into a certificate. A nonzero/timeout/empty/malformed report is diagnostic only. Dead, Unknown, Invalid-or-unreachable and helper-pruned paths are not positive caller validation. The ordinary netTick fixture begins with zero interfaces and a nominally nondue DNS-SD timer; entry values alone do not prove that Tick is reached. The actual ordinary caller and its unresolved other protocol helpers remain in the full independent schedule.

The four false controls bind their exact source assertions and target end-state. Absence of a recognizable non-bottom void result is not treated as effective refutation. There is no missing-clock-requirement control in this schedule, and no global separation clause whose removal was tested. Missing-field finite cases and native invalid-lifetime cases are separately classified. NominalDue/Future fixture labels do not establish Eva branch reachability for the volatile clock.

Importer consumption compares 766 effective function interfaces on the original-body view. Only Tick plus the actual no-RTOS clock and two mutex interfaces are replaced; helpers and body annotations remain original unless a separately recorded loop revision succeeds. Canonical materialization is local candidate publication, not centrally accepted reuse. The importer introduces one declaration-free redundant compound in the normalized Tick print; the audit records both token hashes and checks the exact remaining token stream. Original executable C tokens are unchanged. Failed setup readers and the clock's redundant printed result-frame normalization are preserved.

The source-selection supplement records exactly four omitted baseline units: three strategy units and the generated callee-contract unit containing netGenerateRandRange. The final body closure uses 23 actual translation units; the native closure uses 20 and omits core/socket.c plus two mDNS responder units. Baseline TIP/DnsParseSMT/strategy selection differs from the measured Qed/Alt-Ergo/Z3/CVC5 Typed portfolio; no equal-obligation claim follows. The consumer supplement binds 22 direct calls in 19 unique source callers within that closure, not every repository/profile or indirect callback consumer.

Native scope is actual libc/no-RTOS execution in the captured compiler/ABI, with fifteen type-checked delegating observers and one abort-only IP backend. Poison bytes are initialized C storage and do not stand for Eva uninitialized fields. Read-only and callback/list/interface cases are finite observations. Native packet checks cover reached header counters, not a full independent DNS decoder. Invalid context/service storage and callback UAF are not all excluded by the incomplete candidate prefix requirements. Exact first fault frames, access widths and allocation geometry must be taken from actual logs; signal-only faults do not acquire invented widths. Resource children use a 32 MiB address-space limit and real allocation failures, with environment-specific retained counts.

Inputs are captured before and after each phase, including full Frama-C/Opam/GCC/Python runtime roots, installed shares/plugins/Qed/Why3, compiler children/startfiles, transitive ELF dependencies and measured native headers. Actual linked binary ldd dependencies are checked against the capture. Historical snapshots remain source-bound; future wider captures do not extend earlier coverage. Reusable sources/runners live under specs; raw logs and captures remain external. Production code and installed models are unchanged by this investigation.

The final candidate is the original imported interface set. One loop-only proposal parsed in the reference view but the imported view failed at kernel parsing: `reference to unknown behavior empty. Ignoring loop annotation`, treated as fatal. Its zero-goal capture closed unchanged with reference rc0/imported rc1. The prospective 65-stage driver was never executed. No initializer, domain, header-behavior or helper bridge was added. This is an importer timing blocker, not evidence that the proposed invariants hold.

The completed fixed formal sequence has 64 invocations: one zero-goal parse, nine independent helper attempts, two selected behavior attempts, 39 actual-body Eva/From contexts, seven finite Eva-then-WP attempts, and six independent target/caller/false-control attempts. Eleven WP schedules exported nonempty reports; 13 hit 90s without JSON. Full Tick, ordinary netTick, both selected target behaviors, all seven combined contexts, ChangeInstanceName and SendProbe remain unexported. Timeouts are not inventories or failed-goal lists. Independent clock 2/2, mutex 1/1 each and lock/unlock 5/5 each remain narrow exact-body schedules. ChangeState 10/31 (RTE 7/26) and SendAnnouncement 8/21 (RTE 6/19) do not close their general helper contracts.

All 39 Eva commands exited 0; their raw statuses include Dead/pruned paths and unresolved ordinary caller conditions. The 33 Valid From rows are exclusively `osGetSystemTime` result-from-systemTicks clauses; there is no Tick-wide From proof. The first three missing prefix fields are rejected by exact candidate requirements; missing reached name/state/running/conflict fields and NULL service storage expose initialization/readability alarms inside the incompletely specified general body. The four named false assertions are observed as Invalid-or-unreachable alarms. The conservative validator marks their effective-invalid classification false because it recognizes neither a blank void end-state nor ordinary local-variable end-state bindings as a return marker; this is a reader qualification, not evidence that the false claims hold. Raw falseQuiet local values and falseTransition's PROBING state are retained. The independent false-post schedules export 9/10, 8/10, 7/10, 3/4 respectively, with all four named false goals unproved; quiet and transition also have open exit/termination goals. No false-goal timeout is called a formal refutation.

Native execution completed 298 exact commands and 84 actual GCC-M sets, with four positive runs each 79 cases (69 matrix, four callback mutations, two read-only/sparse, two actual formatter-error, two early cases), 26 controls and four 32 MiB resource children. Each resource run retained 18,463 allocations in this environment, observed actual OUT_OF_RESOURCES, and checked Tick progress. Fifteen real typed delegates and the sole direct/reached IP abort were verified. Signal-only readonly-state failure has no printed access width. Original fault attribution includes: undersized context READ 8 at offset 8 of 1 byte; undersized service READ 1 at offset 16 of 1 byte; callback-freed context READ 8 offset 0 of 56 bytes; callback-grown list READ 1 offset 264 of 248 bytes; entry-freed context READ 8 offset 8 of 56 bytes. NULL interface/service-context diagnostics and the readonly write remain separate categories. Candidate source-line shifts are recorded against their own hashes. Spatial bytes outside and UAF lifetime invalidity are not conflated.

Formal, native, native readiness/preprocessing, read-only validation and failed setup captures all retain their exact prior bytes. The final validation checked all 64 argv/status rows, 50 literal seven-column CSV exports, strict nonempty proof schemas and unique four-part goal keys; completed schedules have no overlapping goal keys here, but their different scopes still are not summed into a general proof. Native audit independently rechecked 298 argv, 84 header sets, 15 delegate bindings, actual ldd dependencies, all observed control categories and numerical geometry. No new production defect is established by these invalid-memory fixture controls. Captured policy/feature test outcomes and final manifest totals are attached only by the publication step after success.


| Final schedule | Passed/total | RTE passed/total | Completed nonempty export |
|---|---:|---:|---|
| wp-osGetSystemTime | 2/2 | 1/1 | True |
| wp-osAcquireMutex | 1/1 | 0/0 | True |
| wp-osReleaseMutex | 1/1 | 0/0 | True |
| wp-netLock | 5/5 | 1/1 | True |
| wp-netUnlock | 5/5 | 1/1 | True |
| wp-dnsSdResponderChangeState | 10/31 | 7/26 | True |
| wp-dnsSdResponderChangeInstanceName | None/None | None/None | False |
| wp-dnsSdResponderSendProbe | None/None | None/None | False |
| wp-dnsSdResponderSendAnnouncement | 8/21 | 6/19 | True |
| wp-early-tick | None/None | None/None | False |
| wp-quiet-tick | None/None | None/None | False |
| combined-emptyTick | None/None | None/None | False |
| combined-mixedQuiet | None/None | None/None | False |
| combined-idleConflict | None/None | None/None | False |
| combined-callbackSparseTail | None/None | None/None | False |
| combined-callbackRedirects | None/None | None/None | False |
| combined-probeFirstNominalDue | None/None | None/None | False |
| combined-ordinaryNetTick | None/None | None/None | False |
| wp-dnsSdResponderTick | None/None | None/None | False |
| wp-netTick | None/None | None/None | False |
| wp-falseNull | 9/10 | 0/0 | True |
| wp-falseQuiet | 8/10 | 0/0 | True |
| wp-falseTransition | 7/10 | 0/0 | True |
| wp-falseClock | 3/4 | 0/0 | True |

Schedules overlap and are not added. Full four-part goal identities, seven-field literal CSV, controls, failed exports and exact argv remain in the external read-only reports. The unchanged candidate received actual-body Eva/From, fresh finite combined and independent modular schedules; no prior result fills an open obligation.

Evidence: /home/moy/framac-proof-evidence/dns-sd-lifecycle-20261230/tick
Result SHA256: d14105d37e51509cf91c714e35fd48f79847db08b64ea2349f1e2f7b5efea79d
Assets: 71; raw files: 16048; closed stable captures: 17. Captured31 policy+15feature tests passed. Worker self-review only; reviewed/accepted/certified=false.
