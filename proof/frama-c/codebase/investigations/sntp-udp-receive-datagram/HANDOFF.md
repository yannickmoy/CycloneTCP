# UDP receive handoff

C-only readable/initialized receiveQueue and conditional writable output length. No-wait empty behavior proposes TIMEOUT/zero output and length/result frame. Other pending/blocking/general alias/lifetime scopes remain open. No target From or termination/no-exit theorem; H/helpers/loops unchanged. Measured IPv4+IPv6/Ethernet/noRTOS profile.

Reviewed, accepted and certified are false. No substantive refinement or executable/helper/public-header/model change.

Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-udp-receive-datagram.json` SHA256 `255decc11decbeed37a7ed253d9b64b1159dac4a744bfc12709d6831c63761b5`.
Annotation patch `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/candidate-udp-receive-datagram.patch` SHA256 `5d5b13d9aab082d3483dc5c5c3fd8155e9cea450c41bdb2fb64fe5a9b69075bc`.
Detailed scope/replay `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-receive-datagram/final01-tools/SCOPE.md`.

| Schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| pilot/wp-target | False | 0 / 0 | 0 / 0 |
| pilot/wp-original | False | 0 / 0 | 0 / 0 |
| pilot/wp-no-wait-empty | True | 45 / 45 | 0 / 0 |
| pilot/wp-posts | True | 2 / 2 | 0 / 0 |
| pilot/wp-frames | True | 43 / 43 | 0 / 0 |
| pilot/wp-false | True | 2 / 3 | 0 / 0 |
| pilot/wp-missing-queue-init | False | 0 / 0 | 0 / 0 |
| pilot/wp-missing-output-valid | False | 0 / 0 | 0 / 0 |
| pilot/wp-helper-netBufferRead | True | 22 / 36 | 20 / 31 |
| pilot/wp-helper-netBufferFree | True | 9 / 11 | 0 / 0 |
| pilot/wp-helper-netBufferAlloc | True | 22 / 35 | 17 / 25 |
| pilot/wp-helper-netBufferSetLength | True | 110 / 127 | 62 / 73 |
| pilot/wp-helper-memPoolAlloc | True | 4 / 6 | 1 / 2 |
| pilot/wp-helper-memPoolFree | True | 3 / 4 | 0 / 0 |
| pilot/wp-helper-osAllocMem | True | 2 / 3 | 0 / 1 |
| pilot/wp-helper-osFreeMem | True | 2 / 3 | 0 / 0 |
| pilot/wp-helper-udpUpdateEvents | True | 24 / 37 | 22 / 35 |
| pilot/wp-helper-netLock | True | 4 / 5 | 1 / 1 |
| pilot/wp-helper-netUnlock | True | 4 / 5 | 1 / 1 |
| pilot/wp-helper-osResetEvent | True | 0 / 1 | 0 / 1 |
| pilot/wp-helper-osWaitForEvent | True | 0 / 3 | 0 / 3 |
| pilot/wp-helper-osSetEvent | True | 0 / 1 | 0 / 1 |
| pilot/wp-helper-osAcquireMutex | False | 0 / 0 | 0 / 0 |
| pilot/wp-helper-osReleaseMutex | False | 0 / 0 | 0 / 0 |
| pilot/wp-helper-netBufferAt | True | 25 / 39 | 13 / 19 |
| pilot/wp-helper-netBufferWrite | True | 22 / 36 | 20 / 31 |
| pilot/wp-caller-socketReceiveMsg | True | 7 / 21 | 4 / 14 |
| pilot/wp-caller-requirements-socketReceiveMsg | True | 1 / 5 | 0 / 0 |
| pilot/wp-caller-socketReceiveFrom | False | 0 / 0 | 0 / 0 |
| pilot/wp-caller-requirements-socketReceiveFrom | True | 1 / 5 | 0 / 0 |
| pilot/wp-fixture-quiet | True | 15 / 21 | 0 / 0 |
| pilot/wp-fixture-blocking | True | 3 / 8 | 0 / 0 |
| pilot/wp-fixture-pending | True | 6 / 17 | 0 / 0 |
| pilot/wp-fixture-ordinary | True | 0 / 8 | 0 / 0 |
| combined/emptyDontWait-target | True | 4 / 4 | 0 / 0 |
| combined/emptyDontWait-caller | True | 0 / 2 | 0 / 0 |
| combined/blockingEmpty-target | True | 47 / 47 | 0 / 0 |
| combined/blockingEmpty-caller | True | 0 / 2 | 0 / 0 |
| combined/pendingEmptyPeek-target | True | 47 / 47 | 0 / 0 |
| combined/pendingEmptyPeek-caller | True | 0 / 2 | 0 / 0 |

Schedules overlap and cannot be summed. Failed/empty/missing exports remain nonpositive. Independent/combined/native and actual callers are separate. Finite frames/From include inactive/pruned/Unknown rows; no explicit target dependency guarantee is proposed.

| Finite context | Kind | Status counts |
|---|---|---|
| pilot/eva-scoped-emptyDontWait | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-emptyExtraFlags | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-readonlyEmptySocket | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-missingQueueInit | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-nullMessage | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-nullSocket | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-callerMsgEmpty | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-callerFromEmpty | assigns clause | {"Valid": 1} |
| pilot/eva-false-emptyDontWait | assigns clause | {"Valid": 1} |
| pilot/eva-missing_queue_init-missingQueueInit | assigns clause | {"Dead": 1} |
| pilot/eva-missing_output_valid-nullMessage | assigns clause | {"Dead": 1} |
| combined/emptyDontWait-target | assigns clause | {"Valid": 1} |
| combined/emptyDontWait-caller | assigns clause | {"Valid": 1} |

Native: four positive processes each MATRIX1680/EMPTY4/BLOCKING2/READONLY1/QUEUE2;20 memory/overlap/lifetime/readonly/assertion controls. Actual queue/allocation/copy/free/noRTOS bodies and two exact-type real allocation delegates, no backend exclusions. Ordinary socket callers remain formal-only. Captured policy31/feature15 passed.

Sealed 623 assets / 1631 raw files / 16 input manifests / 35 reports; 19906 prior hashes verified.

Limitations:
- # Source-bound UDP receive result
- The candidate is a C-only body contract, not public API/helper closure: readable and initialized socket.receiveQueue, plus writable message.length only when DONT_WAIT and the entry queue is NULL. No-wait empty proposes ERROR_TIMEOUT/zero length and the length/result frame. Other behavior is deliberately unbounded. It adds no whole-object initialization or source/output separation, no pointer-init/lifetime bridge and no unconditional pending-path validity. Public H, helpers, loops, models and executable tokens are unchanged. Existing terminates false/exits true gives no termination/no-exit theorem; valid vacuous obligations must not be interpreted as one. No explicit target From guarantee is proposed. Zero substantive refinements were made.
- The actual blocking path writes eventMask, resets the event, unlocks through socket.netContext, reads timeout for actual noRTOS wait, locks through a reread context, then rereads receiveQueue. The measured noRTOS wait tests/clears the event and ignores timeout; mutex pointer formation still needs storage despite empty lock bodies. Pending reads the cached item and real netBufferRead before metadata writes; size zero still reads chunkCount. NonPEEK rereads item.next/item.buffer after stores, frees, then actual udpUpdateEvents rereads socket/interface/event fields. PEEK skips dequeue/free only. Output/cache/socket/interface aliases and concurrency/callback/lifetime changes are not bridged. Family-specific IpAddr initialization does not imply full union/padding initialization. Standard libc contracts and Typed union/packed/flexible-array/alignment/initialization warnings remain assumptions or open boundaries; no Bytes/provider was used.
- Fresh original baseline used15s/1s/par1 and timed out without WP JSON; generated Eva had77Valid/23Unknown properties, context WP also timed out. These are preparation diagnostics, not certificates. Substantive independent batch95commands comprises34diagnostics,27Eva and34WP invocations. It has27completed nonempty schedules, five90s/noJSON timeouts and two empty mutex reports. Full candidate137/original90/both missing-requirement137 and socketReceiveFrom44 are incomplete. Selected no_wait_empty45/45, posts2/2 and frames43/43 overlap and each has zeroRTE; they cannot close unexported whole-function runtime obligations. False-post2/3 leaves the named false goal open. No schedule sum is a universal certificate.
- Actual helpers remain independently open: Read22/36 with20/31RTE, Free9/11zeroRTE, Alloc22/35 with17/25RTE, SetLength110/127 with62/73RTE, At25/39 with13/19RTE, Write22/36 with20/31RTE, UpdateEvents24/37 with22/35RTE. Pool/OS allocation/free and actual event/lock obligations remain separate; empty acquire/release mutex schedules are nonpositive. Actual socketReceiveMsg7/21 with4/14RTE and requirements1/5; socketReceiveFrom44timeout and requirements1/5. Quiet fixtures15/21 have all functional assertions/requirements passed but six termination/exits obligations open. Blocking3/8, pending6/17, ordinary0/8 have zeroRTE and stay separate. Ordinary native socket callers are not exercised. Source-level optional received-NULL success behavior is not promoted to a confirmed API defect without its domain semantics.
- Finite Eva uses actual bodies, sparse fields and real helpers. Quiet/actual blocking empty return ERROR_TIMEOUT, pending empty PEEK returns NO_ERROR in their own target end blocks. The reader binds the normalized single return expression error_0, rather than guessing __retres or another local. Pending bytes has Unknown pointer-value checks in target/Read yet observed copied bytes and length; Unknown is not Invalid. NULL pending buffer at size zero stops at actual Read chunkCount. Missing queue-init has Unknown pointer/alignment and Invalid initialization; missing output validity has Invalid length-store access. False-empty has its own ERROR_TIMEOUT exit and named Invalid negative_post; the validator reports effectiveness only with all three caller requirements Valid and no earlier pruning. Raw Invalid-or-unreachable/Unknown/Dead and full wrapped alarms are preserved. Finite frame/From rows are qualified by context, reachability and behavior, not aggregated into general dependencies.
- Separate combined01 performs six fresh-source Eva→WP invocations, with no save/load state. emptyDontWait target4/4 contains only complete/disjoint and vacuous termination/exits obligations after Eva; blockingEmpty and pendingEmptyPeek target47/47 additionally contain the no_wait_empty frame on an inactive behavior. All have zeroRTE. Each caller0/2 retains termination/exits only. These are not new independent runtime/postcondition proofs; raw Eva states and model warnings remain essential. No alarm in these finite contexts is distinct from full helper safety. All cross-scope goal overlaps are explicitly retained.
- Native executed182exact commands with32actual-M sets before/after, strict empty logs without exceptions, byte-identical original/scoped preprocessed executable forms and four positive plain/sanitized processes. Each reports MATRIX1680 EMPTY4 BLOCKING2 READONLY1 QUEUE2. The matrix is7lengths*5capacities*2PEEK*2DONT_WAIT*3addressfamilies*4offsets; real allocation-backed multi-chunk queues/copy/free and actual noRTOS events/locks are used. Two exact-type allocation/free observers delegate actual bodies; no backend is excluded or successful provider fabricated. Source/pointer lifetime/alias observations are captured compiler/ABI results, not portable provenance theorems. Sparse native poison/sanitizer silence does not establish field initialization; source/Eva evidence remains separate.
- Twenty native controls are separate from positive matrices. NULL socket/message and pending NULL NetBuffer report UBSan member accesses with no inferred width. The one-byte Socket control reports READ8 at offset1064,1063bytes after its allocation. Overlapping actual Read reports memcpy-param-overlap for8bytes, destination source+1, offsets289/288 in1536bytes. Readonly pending PEEK Socket and readonly empty-output message report WRITE SEGV with no width. A Socket placed inside its queue allocation reports actual UpdateEvents WRITE4 at offset536 in the1536byte freed chunk. The latter is an off-ownership/lifetime control, not an ordinary caller exploit or an enforced general candidate exclusion. Two deliberate timeout/dequeue assertions abort in each sanitized build. Every attribution binds raw log hash, first project frame, exact source/hash/line and actual geometry. No new confirmed ordinary-domain implementation defect was found; prior SendDatagram payload narrowing remains separately documented and unapplied here.
- All original/candidate/config/registry/task/generated source inputs, consumed native headers,751 recursively enumerated installed-share files and eight resolved tools were hashed before/after. Native actual-M coverage is actual consumed headers, not exhaustive SDK/libc-runtime capture. All current phase captures close unchanged with no exceptions. Historical prior-bundle qualifications, including earlier allocation output mutation and old SendDatagram superseded-review log, remain unchanged and are not generalized to this task. Complete exports require rc0/no timeout/exact nonempty function+goal+behavior+property identity and strict boolean Valid; failed/partial/malformed/empty reports remain diagnostic. The seven physical TSV fields, behavior continuations, literal bytes and duplicate multiplicity are preserved. Fresh-output validator accepts genuine solver/export variance while checking completed goal identities and source/config/tool boundaries.
- Portable replay takes explicit baseline, candidate/native assets, exact plans, header manifests, selection, phase paths and output paths; source roots derive from cwd. formal01-assets/replay.py and native01-tools/capture_headers.py/replay_native.py retain exact approved argv; combined01-assets/replay_combined.py is separate. final01-tools/validate.py is read-only except its fresh report directory. PUBLICATION_PLAN.json pins the actual expected→capturedvalidation→captured31policy/15feature→seal sequence; policy/feature passes are reported only after their actual captured logs close. All reviewed/accepted/certified flags remain false. Next prepared UDP DumpHeader/UpdateEvents require fresh queue/lease deduplication; no helper result transfers as accepted proof. 

Portable replay:
- `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-receive-datagram/formal01-assets/replay.py` explicit baseline/candidate01/native01/schedule/header/selection paths.
- `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-receive-datagram/native01-tools/capture_headers.py` then `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-receive-datagram/native01-tools/replay_native.py`, exact32 optimized-header sets and real delegates.
- `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-receive-datagram/combined01-assets/replay_combined.py`, separate fresh-source Eva→WP, no saved states.
- `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-receive-datagram/final01-tools/validate.py` explicit fresh phase/plan/capture paths; exact publication commands pinned in the final plan.

Next prepared targets: udpDumpHeader under separate active trace profile, then udpUpdateEvents; fresh queue/lease deduplication required. No prior helper proof transfer.
