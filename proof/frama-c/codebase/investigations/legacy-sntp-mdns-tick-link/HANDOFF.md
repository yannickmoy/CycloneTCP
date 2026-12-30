# mDNS Tick/LinkChange handoff

**Investigated; reviewed=false, accepted=false, certified=false.**

This is a bounded functional investigation of `mdnsResponderTick` and `mdnsResponderLinkChangeEvent`, with reviewed/accepted/certified=false. The initial candidate changes only C-definition annotations against the captured dirty baseline. The public responder header, executable code, helper C/H and loops, feature configuration and installed models remain unchanged. The full contracts cannot be placed in the unchanged public header before NetInterface/NetContext become complete; parsed C-definition/caller evidence is not matched public API closure.

The measured profile enables IPv4, IPv6 and additional records, disables DNS-SD and RTOS, and explicitly undefines Linux/FreeBSD platform macros. The actual selected `osGetSystemTime` body reads volatile `systemTicks`; its existing C/H has no new frame/postcondition. Tick NULL exits before fields/clock. Every non-NULL Tick caches the interface, samples the clock, then dispatches on live state and separately checks both pending queues. Unknown state skips only the state block. Quiet behaviors therefore require both queue buffers NULL and only the fields reached by the chosen guard. No full context/interface/slot initialization or writable unused storage is introduced. Active transitions, timers, messages, callbacks and remaining general domains stay outside the candidate's bounded frame guarantee.

Link NULL exits immediately. Non-NULL Link calls actual DeleteMessage for IPv4 then IPv6 before actual ChangeState(INIT,0). NULL-buffer Delete leaves length/header untouched without reading them. The empty_no_callback behavior requires only those NULL buffer fields, NULL callback, writable four state outputs and actual clock initialization; it allows timestamp/timeout/retry/state writes, states non-clock post values/output initialization, and gives grouped clock/control dependencies. It does not claim timestamp equality to entry/post volatile clock or general ownership cleanup. Actual ChangeState samples the clock, unlocks, rereads callback/interface, calls it, then rereads netContext for relocking. No callback frame/lifetime or equality bridge is assumed.

Independent full-target schedules, selected behaviors, actual helper schedules, ordinary netTick/netProcessLinkChange requirement cuts, constructed callers, finite Eva/From rows and controls are distinct. Completed WP requires rc0, no timeout and exact nonempty report/announcement with unique goal/behavior plus function/property and strict boolean valid verdicts. Empty/missing/failed/partial exports and console counts are diagnostics only. Selected frames do not establish all-path RTE/helper/termination/caller closure. No overlapping goal sets are aggregated. Inactive, Unknown, Invalid, Dead/pruned or requirement-failing finite rows are retained separately. Missing-clock initialization may be insensitive because the actual global has static initialization.

Both formal and native source sets include the same19 real helper translation units, including Ethernet allocation. Existing libc/string, parser/formatter, packed/union, allocator, network and callback contracts/model gaps remain explicit. Actual body inclusion alone is not independently proved helper closure. Functional range-generator calls retain their existing contract; no primitive, randomness-quality, authenticity, cryptographic or delivery claim is made. The actual source order retains ignored helper errors, unsigned counter/timeout wrap, cached Tick interface/time and later live reads.

Corrected native02 observations are finite original/scoped plain/sanitized executions through actual helpers and delegating observers. The fixture's poison-filled objects differ from Eva's uninitialized sparse storage. Scenario groups cover state transitions, measured signed-cast timer boundaries, owned pending queues, deletion/callback ordering, cached interface/time despite callback mutation, NULL exits, readonly quiet contexts and actual clock samples. The callback bodies explicitly mutate fields/global clock; the clock observer itself only delegates and records. Matching finite samples do not imply universal equality. Signed uint32-to-int32 conversion and full-object byte comparisons are captured compiler/ABI observations, not portable provenance/effective-type theorems. No native ordinary netTick/netProcessLinkChange caller coverage is claimed.

Negative native controls remain separate from positive domains: undersized storage, reached NULL interface, readonly outputs, unknown-state due malformed queue, shared buffer outside ownership, callback nulling reread context, callback freeing storage outside lifetime, direct/reached abort-only IP backend, and false preservation/clock assertions. Actual sanitizer categories and accessed width/address/allocation bounds are retained from raw logs; no instruction width is inferred for the timestamp-store SEGV. The sole excluded IP backend aborts. Real source-selection failures are actual return values; no successful network/allocation provider is substituted. Distinct linked actual/wrapper symbols and ASan references are binding evidence, not a general libc/runtime identity theorem.

All751 installed share files, resolved executables, source/header/config/provider inputs and actual GCC-M native dependencies are captured and re-enumerated before/after. Actual-M coverage is not exhaustive SDK, loaded libraries/plugins, dynamic runtime or compiler-subprogram capture. Absent trace macros are not explicit zero definitions. Exact original/candidate preprocessing and unchanged helper contracts are audited, alongside the narrow three-object sign-compare policy. Tests, when authorized, receive contemporaneous per-invocation input capture; older batches keep their historical qualifications. Portable read-only validation accepts explicit fresh baseline/formal/native paths and real solver/export variance while retaining exact source/header/argv/goal identities and literal seven-field TSV bytes/duplicates. Historical rows never replace fresh missing output.

The unchanged pilot01 executed162 commands:58 preparation diagnostics,65 Eva contexts and39 WP stages. WP produced20 completed nonempty exports,2 empty mutex schedules and17 incomplete90-second exports. Full Tick timed out with601 announced goals and no completed report; full Link exported8/20 with0/2 RTE. NULL selected Tick70/70 and Link6/6 have zero RTE. Each of six quiet Tick behavior schedules timed out; selected empty Link exported0/10. The clock body exported1/1 RTE without an independently checked frame contract. ChangeState5/23 (RTE3/19), Delete4/14 (2/8), BufferFree9/11 (zero RTE), Lock and Unlock each4/5 (1/1), SendProbe11/36 (9/34), Announcement3/12 (1/10) and Create23/85 (21/77) remain separate actual-helper scopes. ChangeHostname, AdditionalRecords, SendMessage and UDP timed out. Both false-post controls exported0/1; missing-initialization controls retain their actual Invalid, Unknown, timeout or masked outcomes. Constructed target callers exported178/190, helper callers2/11 and ordinary caller requirements timed out. Original general Tick timed out; original general Link exported2/4. These counts describe different schedules and are never summed as a certificate.

The WP logs warn that the targets lack default assigns despite named behavior frames. Generated Typed hypotheses include Tick separation of context from systemTicks and MDNS_IPV6_MULTICAST_ADDR, and Link separation of context from systemTicks. They are model hypotheses, not additional candidate requirements or proven alias closure. Unsupported alignment and function-pointer validity checks remain explicit. Eva treats the actual volatile clock/sample as top: nominal due/future fixture names do not prove which timer branch ran. Missing initialization can stop propagation and leave later rows Dead. Quiet finite Valid frame rows locate the merged function contract; the reader conservatively leaves unnamed behavior attribution unresolved. Neither those rows nor helper-qualified finite dependencies establish universal frame/caller safety.

The original native01 capture closed after265 commands:256 successful commands,8 SIGABRT controls and mode9 rc1 with an empty log. Only the original sanitized72-scenario positive leg and controls1..8 executed; later modes/plain/scoped legs did not. The fixture kept linkState false in mode9, so actual IPv4 source selection skipped the intended IP boundary. This was not a sanitizer failure. Its old SendMessage real/wrap declarations used MdnsMessage*/uint16_t rather than actual const MdnsMessage*/uint_t; historical observations remain captured-ABI evidence, not exact-type delegation. All failed outputs remain immutable.

Separately reviewed native02 changed only that mode9 linkState, the exact SendMessage declaration/definition types and27 compile-time compatibility assertions for13 real/wrap delegates plus the excluded IP wrapper. Its driver was byte-identical. Corrected header discovery and42 strict commands closed before program execution. Native02 completed all295 planned commands:269 rc0 and26 SIGABRT. Each original/scoped plain/sanitized execution reported the same72 scenarios (24 state,20 timer,12 queue,8 Link,1 callback,2 early,2 readonly,3 clock), with93 actual clock samples,31 ChangeState,2 probe,4 announcement,9 additional-record,31 Delete,23 Free,21 UDP and5 callback calls. These are four executions of72 scenarios, not288 distinct scenarios or formal closure.

Control1 reports heap-buffer-overflow READ8 starting at allocation+8 for a1-byte allocation (7 bytes past its end; accessed end15 bytes past). Control3 reports a WRITE-memory SEGV at timestamp storage without a reported access width. Shared-buffer control5 reports UAF READ4 at offset0 of a freed1536-byte chunk during cleanup; callback-free control7 reports UAF READ8 at offset0 of a freed560-byte context during the post-callback reread. Controls2/4/6 report reached NULL member access. Both direct and actual-probe IP exclusions abort; false counter, NULL-buffer-length, clock and callback-state assertions abort. Shared-buffer and freed-context controls are outside ownership/lifetime domains and do not establish an ordinary caller path.

Formal pilot01 retains native01 only in native GCC syntax/header commands; neither native fixture is a WP/Eva translation unit. Corrected native02 uses its own native02 fixture and header capture. Portable replay preserves those distinct source bindings and never transfers new native counts to the old formal fixture. Historical failed native01 program execution is preserved separately and need not be repeated in a fresh replay. Both substantive input captures and preparation captures closed unchanged; final validation/tests/publication still require the separately reviewed invocation sequence. No substantive contract refinement or formal rerun occurred.

## Exact independent, selected, helper, caller and control WP schedules

| Stage | Passed / exported | RTE passed / exported | Process / announced |
|---|---:|---:|---|
| pilot/independent-mdnsResponderTick | No nonempty JSON | — | timeout 90s; 601 |
| pilot/selected-absent-mdnsResponderTick | 70/70 | 0/0 | rc 0; 70 |
| pilot/independent-mdnsResponderLinkChangeEvent | 8/20 | 0/2 | rc 0; 20 |
| pilot/selected-absent-mdnsResponderLinkChangeEvent | 6/6 | 0/0 | rc 0; 6 |
| pilot/selected-quiet_unknown | No nonempty JSON | — | timeout 90s; 70 |
| pilot/selected-quiet_stopped | No nonempty JSON | — | timeout 90s; 70 |
| pilot/selected-quiet_link_down | No nonempty JSON | — | timeout 90s; 70 |
| pilot/selected-quiet_empty_name | No nonempty JSON | — | timeout 90s; 70 |
| pilot/selected-quiet_no_address | No nonempty JSON | — | timeout 90s; 70 |
| pilot/selected-quiet_idle | No nonempty JSON | — | timeout 90s; 70 |
| pilot/selected-empty-no-callback | 0/10 | 0/0 | rc 0; 10 |
| pilot/helper-osGetSystemTime | 1/1 | 1/1 | rc 0; 1 |
| pilot/helper-mdnsResponderChangeState | 5/23 | 3/19 | rc 0; 23 |
| pilot/helper-mdnsDeleteMessage | 4/14 | 2/8 | rc 0; 14 |
| pilot/helper-netBufferFree | 9/11 | 0/0 | rc 0; 11 |
| pilot/helper-netLock | 4/5 | 1/1 | rc 0; 5 |
| pilot/helper-netUnlock | 4/5 | 1/1 | rc 0; 5 |
| pilot/helper-osAcquireMutex | No nonempty JSON | — | rc 0;  |
| pilot/helper-osReleaseMutex | No nonempty JSON | — | rc 0;  |
| pilot/helper-mdnsResponderSendProbe | 11/36 | 9/34 | rc 0; 36 |
| pilot/helper-mdnsResponderSendAnnouncement | 3/12 | 1/10 | rc 0; 12 |
| pilot/helper-mdnsResponderChangeHostname | No nonempty JSON | — | timeout 90s; 42 |
| pilot/helper-mdnsResponderGenerateAdditionalRecords | No nonempty JSON | — | timeout 90s; 134 |
| pilot/helper-mdnsCreateMessage | 23/85 | 21/77 | rc 0; 85 |
| pilot/helper-mdnsSendMessage | No nonempty JSON | — | timeout 90s; 75 |
| pilot/helper-udpSendBuffer | No nonempty JSON | — | timeout 90s; 122 |
| pilot/false-tick | 0/1 | 0/0 | rc 0; 1 |
| pilot/false-link | 0/1 | 0/0 | rc 0; 1 |
| pilot/missing-interface-init-mdnsResponderTick | No nonempty JSON | — | timeout 90s; 601 |
| pilot/missing-state-init-mdnsResponderTick | No nonempty JSON | — | timeout 90s; 601 |
| pilot/missing-queue-init-mdnsResponderTick | No nonempty JSON | — | timeout 90s; 601 |
| pilot/missing-clock-init-mdnsResponderTick | No nonempty JSON | — | timeout 90s; 601 |
| pilot/missing-link-callback-init-mdnsResponderLinkChangeEvent | 8/20 | 0/2 | rc 0; 20 |
| pilot/missing-queue-init-mdnsResponderLinkChangeEvent | 8/20 | 0/2 | rc 0; 20 |
| pilot/general-mdnsResponderTick | No nonempty JSON | — | timeout 90s; 111 |
| pilot/general-mdnsResponderLinkChangeEvent | 2/4 | 0/2 | rc 0; 4 |
| pilot/fixture-callers | 178/190 | 0/0 | rc 0; 190 |
| pilot/ordinary-caller-requirements | No nonempty JSON | — | timeout 90s; 61 |
| pilot/fixture-helper-callers | 2/11 | 0/0 | rc 0; 11 |

Completed means rc0/no timeout/exact nonempty schedule, unique goal/behavior plus function/property and strict boolean passed iff verdict valid. Seven-column TSV reconstructs original bytes exactly, preserving recognized continuation newlines and duplicate rows. Overlapping stages are not aggregated into a certificate. No missing report is replaced by console counts or historical evidence.

## Portable fresh replay

From an equivalent CycloneTCP cwd with the complete private assets. Use fresh outputs and each retained formal/native phase once. The unchanged formal phase uses native01 only for native syntax/header diagnostics; corrected native02 uses its own fixture/header capture. The failed historical native01 program is retained and qualified, not rerun or combined with new native results. No helper/caller or prior-result transfer.

```sh
python3 ../tmp/mdns-tick-link/baseline-assets/verify_parallel_model_freeze_v3.py --out proof/frama-c/codebase/out-UNIQUE-baseline-all-models -- python3 ../tmp/mdns-tick-link/baseline-assets/run_baseline.py --out proof/frama-c/codebase/out-UNIQUE-baseline
python3 ../tmp/mdns-tick-link/final-tools01/prepare_views.py --assets ../tmp/mdns-tick-link/candidate01-assets --out ../tmp/mdns-tick-link/fresh-views
python3 ../tmp/mdns-tick-link/capture_native_headers.py --run proof/frama-c/codebase/out-UNIQUE-baseline --views ../tmp/mdns-tick-link/fresh-views --formal-assets ../tmp/mdns-tick-link/candidate01-assets --native-assets ../tmp/mdns-tick-link/native01-assets --native-driver ../tmp/mdns-tick-link/native01-driver --out proof/frama-c/codebase/out-UNIQUE-formal-headers
python3 ../tmp/mdns-tick-link/candidate01-assets/replay.py --run proof/frama-c/codebase/out-UNIQUE-baseline --out proof/frama-c/codebase/out-UNIQUE-pilot --assets ../tmp/mdns-tick-link/candidate01-assets --native-assets ../tmp/mdns-tick-link/native01-assets --native-header-manifest proof/frama-c/codebase/out-UNIQUE-formal-headers/header-dependencies-before.json
python3 ../tmp/mdns-tick-link/capture_native_headers02.py --run proof/frama-c/codebase/out-UNIQUE-baseline --views proof/frama-c/codebase/out-UNIQUE-pilot/views --formal-assets ../tmp/mdns-tick-link/candidate01-assets --native-assets ../tmp/mdns-tick-link/native02-assets --native-driver ../tmp/mdns-tick-link/native02-driver --out proof/frama-c/codebase/out-UNIQUE-native-headers
python3 ../tmp/mdns-tick-link/audit_native_syntax.py --headers proof/frama-c/codebase/out-UNIQUE-native-headers --assets ../tmp/mdns-tick-link/native02-driver --out proof/frama-c/codebase/out-UNIQUE-native-strict
python3 ../tmp/mdns-tick-link/native02-driver/replay_native.py --run proof/frama-c/codebase/out-UNIQUE-baseline --formal proof/frama-c/codebase/out-UNIQUE-pilot --out proof/frama-c/codebase/out-UNIQUE-native --assets ../tmp/mdns-tick-link/native02-assets
python3 ../tmp/mdns-tick-link/final-tools01/launch_validation.py --baseline proof/frama-c/codebase/out-UNIQUE-baseline --phase pilot=proof/frama-c/codebase/out-UNIQUE-pilot --native proof/frama-c/codebase/out-UNIQUE-native --native-view-phase pilot --out proof/frama-c/codebase/out-UNIQUE-validation --capture-out proof/frama-c/codebase/out-UNIQUE-validation-freeze
```

Roots derive from cwd; actual baseline/phase/native/assets/output paths explicit, with formal --baseline-selection available. Formal native-only syntax/header diagnostics retain native01 fixture; corrected native02 program uses separate header capture. Historical failed native01 runtime is preserved history, not a required fresh failed-program replay. Read-only validator accepts genuine solver/export variance. Regenerating expectations for replay is prohibited; supplied frozen expectations bind identities. History/tests/sealing separate.

The final read-only validator retains actual fresh outcomes, export/status differences, all seven fields and every observed goal overlap. Source/config/model/header/provider/command identity is checked before any positive classification. History/test/seal writes are separate from fresh validation.

Result SHA256: `de393bfa1a532cdc7cd75435c206af4010841700ff4e32c933154045d1086362`.
Patch SHA256: `76562dc7f86ae4432a8c39a05e388ec3e10bd1708ec993fd990b395b2989258f`.
Validator SHA256: `aa2f22c2ef63640e3b97e677754c457b2293d3bb69bcfa17993bd641417b825c`.
Assets 164; report artifacts 40; input manifests 13; raw files 3463.
Verified prior hashes 71303; current input hashes 10155.
Policy31/31 and feature15/15 passed with per-invocation contemporaneous captures for this batch. Older test noncapture qualifications and exact inherited historical-version binding remain unchanged.

Coordinator alone reviews, integrates or assigns another lease.
