# DNS-SD Start/Stop source-bound investigation

Targets: `dns_sd/dns_sd_responder.c:dnsSdResponderStart:1` and `dnsSdResponderStop:1`. This investigation covers functional return, frame, dependency, initialization, termination and memory obligations under measured DNS-SD enabled, no-RTOS and trace-inactive configuration. General functions remain unresolved; reviewed/accepted/certified=false. No production implementation, model or configuration is changed.

Original target source SHA256 `6069f14c6655e190b01e6214fcba954b76be320bd5fab3fd06480ac94db45410`; header `e8f1c8475d63dcadaba6f99c6a26518cf183d1f4fb61760302b7f77e73fed9fe`. Four actual formal units are responder, net, no-RTOS OS port and socket.c. Socket supplies the real constant initializer; union/Typed warnings remain. No ordinary project Start/Stop callers were found, including the defining translation unit. The cycle entry is constructed, not an ordinary caller proof.

Both targets return invalid-parameter before logging or context reads on NULL. NonNULL actual order is netLock, running assignment, live-count service-state loop, netUnlock rereading context->netContext, NO_ERROR. Start writes TRUE; Stop writes FALSE. Neither target sends, frees, allocates, changes service names or invokes callbacks. The no-RTOS helper bodies are actual empty mutex operations; netLock/netUnlock still form a mutex member address and require their original valid-read network context domain.

The candidate preserves NULL and zero-count paths. NonNULL requires only reached network/count fields readable and initialized, running writable and the unchanged helper domain. Positive count additionally requires readable initialized list pointer and each reached state writable. State initialization is not required on entry. Reached state fields must be separated from netContext, count, list pointer and running. No whole-context/service initialization is required. Running separation is conservative for Stop when both assigned values are zero; this is explicitly a common scoped domain, not a necessity theorem for every Stop alias. Native overlap observations cannot establish portable effective types or pointer provenance.

Four interfaces are imported into original bodies: the two targets and existing no-RTOS mutex clauses exactly resolved from canonical common_helpers source. Target C/H interface comments alone are stripped in temporary views; all other helper contracts remain unchanged. Actual netLock/netUnlock and mutex bodies have independent schedules. Local interfaces.json publishes an unreviewed source-private revision and affected consumers; it is not central reuse/acceptance. All 530 effective interfaces match the corresponding annotated reference view. All original executable C/H tokens are preserved. Normalized Importer output adds a single redundant compound around one field assignment; a source-specific guard accounts only for that exact no-declaration/no-label/no-lifetime change. No normalized C is used as the production-body analysis input.

Preparation01 retained a failed sidecar import because source TRUE/FALSE macros are not expanded in raw importer text. Separate completion02 reused the two successful reference/bare parses and imported measured literal1/0, matching actual reference contracts and stores. No positive result is attributed to the failed import. The initial function/helper clauses are unchanged in the final revision; no From SELF allowance or initialized-pointer/output bridge is introduced.

One bounded refinement adds a checked loop block to each target: counter bounds, live count/network/list preservation and initialization, running value/initialization, visited state value/initialization, frame and decreasing variant. Every establishment/preservation/frame/variant obligation remains real. The empty state range does not justify requiring unused list-pointer initialization. Final independent, combined and Eva/From schedules use one frozen final snapshot and fresh processes. Selected loop/frame schedules overlap full target schedules and are never added to discharge omitted RTE/call cuts.

Initial independent Start and Stop each completed41/63, with7/17 RTE; the constructed cycle completed20/23 with no RTE and three open Stop network/count/list initialization requirements. Six single-target combined contexts each completed30/35, cycle60/70, all with zero remaining RTE. Helpers exported actual mutex1/1 each and netLock/netUnlock5/5 each with1/1 RTE. Initial finite empty contexts have Valid running dependency rows; populated contexts additionally retain Unknown state-array dependency rows with raw computed SELF. Dead/pruned alias/invalid-input rows are nonpositive. Both false target controls have named invalid assertions on recognized nonbottom target exits; the empty void mutex false-control exit is conservatively unrecognized, while its raw Invalid assertion remains. Native falseMutex is a local false assertion, not a sensitive universal helper-frame test.

Native evidence is bound to the initial annotation snapshot: 106 exact commands,16 before/after actual-M sets, four symbol checks and four linked-runtime dependency checks. Four original/candidate plain/sanitized programs each execute78 positive cases:39 Start/39 Stop calls,76 lock/unlock pairs,112 state comparisons and two direct mutex calls. The72-case matrix covers both targets, counts0..3, three running values and three states; extra cases cover NULL, read-only valid network context and zero-count unused service pointer overlapping running. Byte-frame comparisons cover every other context/service byte. Native poisoned storage is not Eva uninitialized storage.

Four exact-type delegates call the actual netLock/netUnlock/acquire/release bodies, with eight compile-time compatibility assertions. No excluded or successful replacement backend is supplied. Standard libc is used by the fixture, not called by either target. Common strict flags include recorded -Wno-unused-parameter; actual compile logs are empty, with no added warning exceptions. Symbols plus ldd establish finite binding evidence, not general runtime identity. Eight final syntax/preprocessing/actual-M commands check two dependency sets and token-equal final primary-source preprocessing; these execute no new program and do not transfer native counts to final annotations.

There are38 deliberately negative native executions and four separate state/running alias observations. Short context control is READ8 starting at offset0 of a1-byte allocation: first invalid offset1, seven bytes outside. Short service control is WRITE4 starting at offset0 of a1-byte allocation: first invalid offset1, three bytes outside. Read-only context/service controls produce WRITE signals with no reported width; none is inferred. NULL netContext reaches actual netLock member-address formation. Remaining controls check deliberately false NULL-success, running, state, untouched-byte and local mutex assertions. All faults bind their exact first frame/source hash/line; original/candidate line numbers may differ. The alias observations complete with running0 for both targets: Start's prior TRUE store is overwritten by state0, whereas Stop's values coincide. These captured-ABI observations lie outside the shared separation candidate; they do not prove an enforced API exclusion or portability.

Full captures include source/header/contracts/config/runners, Frama/Opam/GCC/Python runtime trees, shares/plugins/Qed/Why3, compiler children/startfiles, transitive ELF dependencies and SDK headers. Actual linked binary dependencies are additionally checked against before-manifests. Source scan/catalog are frozen private copies; no live-main production/catalog capture is required. Policy31 and feature15 tests are engineering regressions under their own contemporaneous capture, not proof closure.

Administrative qualification: the reused historical launcher validated assets_sha256/prior_inputs but not a differently named pins field. Initial formal pins were recorded metadata, not an automatic prelaunch gate. A separately captured read-only audit verifies every recorded pin against the actual original stable before/after manifest and current bytes. New private launcher checks all three keys. The earlier Init/Deinit seal is unchanged and separately supplemented at init-deinit-map-pin-qualification01/result02.json; its first auxiliary capture omitted25 current-read asset paths, retained and corrected in capture02. No historical gate or coverage is invented and no analyzer is replayed for this qualification.

The reader preserves successful-exit/non-timeout requirements, nonempty real reports, exact four-part goal keys, unique goal/behavior and strict boolean passed/Valid consistency. Incomplete/empty/malformed exports are diagnostic; full literal seven-field TSV, wrapped behaviors and duplicate rows remain intact. Contextual From, finite invariants, unsupported RTE and model hypotheses are separate from universal proofs. No ordinary ownership/lifetime/concurrent or other RTOS/logging-profile theorem is claimed. No new necessary production repair follows from these invalid-memory and excluded-alias controls.


Final observed results: all47 stages complete, with19 nonempty WP exports and27 Eva entries. Each independent target passes88/88 including17/17 exported RTE. Each selected loop/frame schedule passes56/56 with zero RTE. These schedules include checked invariant establishment/preservation, loop frame and variant; they do not get added to each other. Each single-target finite combined context passes38/38 and the combined cycle76/76, with zero remaining RTE. All four fresh helper schedules repeat the initial outcomes. Independent cycle remains20/23 with the exact Stop network_initialized/count_initialized/list_initialized call cuts. No stronger initialization-output bridge was added to force those caller cuts closed.

The strict final reader retains46 literal seven-field CSV exports/149,939 rows and30 overlapping schedule pairs. The corresponding initial reader retains44 CSV/143,637 rows. The executed target's11 loop invariants are Valid in empty/one/two contexts; the other unexecuted target's loop rows are Dead and not counted as positive. Default populated state-array From remains Unknown with computed SELF; the bounded min-loop-unroll4 comparison on the same final source leaves both one-service dependency results unchanged (running Valid, state Unknown). This comparison has one zero-goal parse and two Eva entries, no WP and no universal dependency claim. No further refinement follows. There is no separate returned-value From clause; exact return posts are checked independently.

Consequently both general-function accepted/proved-all-requested sets remain empty despite the complete positive exported WP safety/post/frame schedules. Missing dependency closure, the conservative common separation domain and unsupported model checks remain separate limitations. The independent all-goal successes do not imply ordinary caller establishment of preconditions. Precise goal identities/formulas, actual nonpositive properties and raw logs are preserved for review.

Actual warning scopes are retained: WP announces skipped alignment and invalid-function-pointer RTE guards (unsupported aligned/valid_function). These are not silently included in the17 exported RTE goals. The source set exposes the real socket constant's union/Hoare warning at core/socket.c49 and an unrelated net.c428 incompatible function-call type conversion. Reader warning-like lines naming NAT's existing 'unsupported' behavior are property-report text, not additional target warning diagnoses. No function-pointer callback is executed by Start/Stop.

Final source/proof capture closes56,609 inputs unchanged; precision comparison56,613; final read-only validation56,834. The initial combined read-only formal/native/canonical/identity audit closes64,149. Source-bound arbitrary native invalid storage does not establish a necessary implementation repair. Ten prior delivery anchors remain unchanged; this is not a new complete rehash of all prior evidence.


| Initial schedule | Passed/total | RTE passed/total | Completed nonempty export |
|---|---:|---:|---|
| wp-osAcquireMutex | 1/1 | 0/0 | True |
| wp-osReleaseMutex | 1/1 | 0/0 | True |
| wp-netLock | 5/5 | 1/1 | True |
| wp-netUnlock | 5/5 | 1/1 | True |
| combined-emptyStart | 30/35 | 0/0 | True |
| combined-oneStart | 30/35 | 0/0 | True |
| combined-twoStart | 30/35 | 0/0 | True |
| combined-emptyStop | 30/35 | 0/0 | True |
| combined-oneStop | 30/35 | 0/0 | True |
| combined-twoStop | 30/35 | 0/0 | True |
| combined-cycle | 60/70 | 0/0 | True |
| wp-dnsSdResponderStart | 41/63 | 7/17 | True |
| wp-dnsSdResponderStop | 41/63 | 7/17 | True |
| wp-cycle | 20/23 | 0/0 | True |
| wp-falseStart | 12/13 | 0/0 | True |
| wp-falseStop | 12/13 | 0/0 | True |
| wp-falseMutex | 2/3 | 0/0 | True |

| Final schedule | Passed/total | RTE passed/total | Completed nonempty export |
|---|---:|---:|---|
| wp-osAcquireMutex | 1/1 | 0/0 | True |
| wp-osReleaseMutex | 1/1 | 0/0 | True |
| wp-netLock | 5/5 | 1/1 | True |
| wp-netUnlock | 5/5 | 1/1 | True |
| wp-loop-frames-dnsSdResponderStart | 56/56 | 0/0 | True |
| wp-loop-frames-dnsSdResponderStop | 56/56 | 0/0 | True |
| combined-emptyStart | 38/38 | 0/0 | True |
| combined-oneStart | 38/38 | 0/0 | True |
| combined-twoStart | 38/38 | 0/0 | True |
| combined-emptyStop | 38/38 | 0/0 | True |
| combined-oneStop | 38/38 | 0/0 | True |
| combined-twoStop | 38/38 | 0/0 | True |
| combined-cycle | 76/76 | 0/0 | True |
| wp-dnsSdResponderStart | 88/88 | 17/17 | True |
| wp-dnsSdResponderStop | 88/88 | 17/17 | True |
| wp-cycle | 20/23 | 0/0 | True |
| wp-falseStart | 12/13 | 0/0 | True |
| wp-falseStop | 12/13 | 0/0 | True |
| wp-falseMutex | 2/3 | 0/0 | True |

Schedules overlap; these counts are not added. The final function/helper interfaces and source sets equal initial ones; only checked loop annotations differ. Full four-part goal identities, seven-field CSV, failure exports, controls and argv are in the external read-only reports.

Evidence: /home/moy/framac-proof-evidence/dns-sd-lifecycle-20261230/start-stop
Result SHA256: 9246af0e11d7339e584996462e1eccf7d53bf7bdebb01451d70defee5221402a
Assets: 74; raw files: 14762; closed stable captures: 15. Captured31 policy+15feature tests passed. Worker self-review only; reviewed/accepted/certified=false.
