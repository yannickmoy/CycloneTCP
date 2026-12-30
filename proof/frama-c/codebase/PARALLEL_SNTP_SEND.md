# Parallel SNTP request formatting and send boundaries

The coordinator replayed `sntpClientSendRequest` with actual formatting, clock, socket-dispatch and functional random-state helpers. Exact fresh outcomes follow below. The target remains reviewed=false, accepted=false and certified=false. Private NULL/inert error scopes exclude an ordinarily opened UDP socket; neither scoped counts nor successful conditional callers establish general network or helper-chain closure.

The body formats 48 bytes, sets version/client mode, records actual time, calls the real RNG twice, stores network-endian transmit timestamps and sets messageLen before socket rejection. RECEIVING is assigned only after NO_ERROR. The production GetTimestamp caller cleans up and resets INIT after these errors. NULL context is not guarded by this internal helper. There is no fabricated successful send provider.

The NULL scope requires writable reached outputs; readable initialized version, netContext, socket and serverPort; valid network context storage; and initialized RNG state/entropy. Separation protects the netContext/socket fields reread after RNG writes. It adds no state, server-IP payload, old-message or whole-context initialization requirement and no version range restriction. The inert scope additionally protects initialized type/netContext fields of a non-NULL socket whose type excludes STREAM/DGRAM/RAW_IP/RAW_ETH. Full IpAddr storage must be readable for its aggregate copy, while unused payload/padding need not be initialized. Exact contracts and preservation guards remain in the private assets.

Actual socketSendTo declaration and definition contracts are omitted only in scoped views. Normalized declaration/body audits and final inlined target checks exclude residual assumed statement contracts for socketSendTo and the actual clock. Existing RNG/endian/lock contracts are checked separately; open bit-helper obligations qualify dependent results. Formal memset still uses the approved local-no-non-escaping libc specification and is not an independently proved body. Typed packed-byte/word, union, incompatible-pointer and unsupported-check warnings remain recorded. Bytes and installed model changes are not used.

Worker final06 NULL partitions covered exactly 197 goals once, proving 171, with 90/100 RTE. Its inert inventory and RTE/frame categories timed out without JSON; completed inert categories were not aggregated. Fresh coordinator inventories and partitions are audited independently. Qed inventories are diagnostic generation records, not additional portfolio successes. Partition selection, target and prover options occupy the intended WP stage; raw `(goal, behavior)` union equality, absence of overlaps and matching command inputs are required. No historical best-of count is substituted.

Worker bit/word/other helper counts were 113/118, 31/31 and 15/15. Conditional NULL/inert callers were 99/100 and 121/121; missing-port/socket callers retained their requirement gaps. General GetTimestamp, Send and full selected helper-chain attempts remained unresolved. Every fresh report or missing-report status is listed below, including failed goal identifiers in the machine record. Failed false-post goals remain controls, not proofs of consistency or general safety.

Four clean finite actual-body contexts supply 14 target From properties and 20 RNG/endian helper From properties. Fourteen negative Dead clauses and 24 Valid clauses from false-post contexts are excluded from positive totals. These are bounded context checks, not universal dependency proofs. Caller WP assumes the scoped target specification and cannot discharge its remaining body/helper obligations.

Each original/NULL/inert native build executes 2,837 calls: 2,430 direct Send calls, 405 actual GetTimestamp calls and two ABI/effective-type-qualified overlay observations. It covers nine versions, five clock boundary values, six entry states, three socket modes and three byte-state fixtures, checking complete object frames, packet layout and untouched packet tail. Two additional calls to the same actual RNG supply a callsite reference state; this is not an independent RNG oracle or security/randomness claim. Twelve excluded backends always abort; 19 direct/routed SIGABRT controls per build verify those boundaries. Assertions and UBSan are enabled. These finite checks do not prove general initialization or effective-type safety.

The RNG-tail overlay changes state despite send error, and the packet overlay changes the socket type later read by dispatch. Those ABI-qualified observations motivate preservation conditions; they are not portable alias theorems or external reachability claims. Native bodies are preserved, with 30 generated C/H identities and eight preprocessing comparisons checked.

All 7,985 worker inputs, 471 raw artifacts, 57 top-level artifacts and 1,839 earlier hashes were verified during staging. The worker retains four historical SNTP snapshot annotations; consumed captured C/H instead match the coordinator's original source bytes. Both historical versions and raw diffs are retained. The other explicit source dependencies and consumed baseline command/configuration inputs match. Generated interfaces and strategy units excluded by the driver remain provenance only. Fresh source/config/task and all 751 installed share files are frozen and checked, including path sets and selected executable resolution; this does not capture the entire operating system or dynamic libraries.

History remains separate: native fixture errors in 01/02, a parse failure in 03, monolithic timeouts in 04, and interrupted 05 with an empty no-prover inventory and an unintended first WP stage. No 05 coverage/resource-compliance claim is used. Corrected06 uses Qed-only inventories and properly placed selectors. Candidate04/final06 executable and view identities remain preserved. All 31 policy and 15 feature tests pass after import.

The [worker handoff](parallel-sntp-send/WORKER_HANDOFF.md), [coordinator audit](parallel-sntp-send/coordinator-review.json) and [machine record](parallel-sntp-send-results.json) retain exact evidence. Replay `assets/replay.py` from an isolated CycloneTCP root with a fresh baseline containing SendRequest, `--assets` and fresh `--out`, wrapped in `model_freeze_all.py`; run `summarize-final.py` afterward. `audit_coordinator.py` intentionally references preserved local history. Use one Frama-C process and prover job. Private contracts are not installed as production interfaces.

Fresh coordinator partition accounting:

- null: 171/197, RTE 90/100; exact disjoint inventory coverage.
- inert: incomplete coverage; no aggregate. Missing reports: assertions, frames.

| Schedule | Coordinator result | RTE Valid/total | Role |
|---|---:|---:|---|
| rng-bit-body | 115/118 | 76/79 | Scoped portfolio or control; qualifications apply |
| rng-word-body | 31/31 | 9/9 | Scoped portfolio or control; qualifications apply |
| clock-endian-lock-bodies | 15/15 | 3/3 | Scoped portfolio or control; qualifications apply |
| partitions-null/inventory | 165/197 | 84/100 | Qed inventory only |
| partitions-null/posts | 2/8 | 0/0 | Scoped portfolio or control; qualifications apply |
| partitions-null/assertions | 90/100 | 90/100 | Scoped portfolio or control; qualifications apply |
| partitions-null/frames | 69/74 | 0/0 | Scoped portfolio or control; qualifications apply |
| partitions-null/callee-requirements | 4/9 | 0/0 | Scoped portfolio or control; qualifications apply |
| partitions-null/flow | 6/6 | 0/0 | Scoped portfolio or control; qualifications apply |
| partitions-inert/inventory | 129/197 | 70/100 | Qed inventory only |
| partitions-inert/posts | 0/8 | 0/0 | Scoped portfolio or control; qualifications apply |
| partitions-inert/assertions | No JSON; announced 100 | Unavailable | Unresolved |
| partitions-inert/frames | No JSON; announced 74 | Unavailable | Unresolved |
| partitions-inert/callee-requirements | 3/9 | 0/0 | Scoped portfolio or control; qualifications apply |
| partitions-inert/flow | 1/6 | 0/0 | Scoped portfolio or control; qualifications apply |
| false-null-post-control | 1/8 | 0/0 | Scoped portfolio or control; qualifications apply |
| false-inert-post-control | 0/8 | 0/0 | Scoped portfolio or control; qualifications apply |
| caller-sendSparseNull | 100/100 | 0/0 | Scoped portfolio or control; qualifications apply |
| caller-sendSparseInert | 120/121 | 0/0 | Scoped portfolio or control; qualifications apply |
| caller-sendBadPort | 96/98 | 0/0 | Scoped portfolio or control; qualifications apply |
| caller-sendBadSocket | 103/104 | 0/0 | Scoped portfolio or control; qualifications apply |
| affected-general-caller-null | 10/32 | 8/16 | Scoped portfolio or control; qualifications apply |
| affected-general-caller-inert | No JSON; announced 49 | Unavailable | Unresolved |
| send-general | No JSON; announced 47 | Unavailable | Unresolved |
| send-general-helper-chain | No JSON; announced 579 | Unavailable | Unresolved |

Goal outcome differences: {"caller-sendBadPort": [{"behavior": null, "coordinator_passed": false, "coordinator_verdict": "timeout", "goal": "typed_sendBadPort_assigns_normal_part41", "worker_passed": true, "worker_verdict": "valid"}], "caller-sendSparseInert": [{"behavior": null, "coordinator_passed": false, "coordinator_verdict": "timeout", "goal": "typed_sendSparseInert_assigns_normal_part44", "worker_passed": true, "worker_verdict": "valid"}], "caller-sendSparseNull": [{"behavior": null, "coordinator_passed": true, "coordinator_verdict": "valid", "goal": "typed_sendSparseNull_assigns_normal_part42", "worker_passed": false, "worker_verdict": "timeout"}], "rng-bit-body": [{"behavior": null, "coordinator_passed": true, "coordinator_verdict": "valid", "goal": "typed_netGenerateRandBit_assert_rand_feedback_1", "worker_passed": false, "worker_verdict": "timeout"}, {"behavior": null, "coordinator_passed": true, "coordinator_verdict": "valid", "goal": "typed_netGenerateRandBit_assert_rand_feedback_3", "worker_passed": false, "worker_verdict": "timeout"}]}

Stage status differences: {"partitions-inert/inventory": {"coordinator": {"returncode": 0, "schedules": ["197"], "timeout": null}, "worker": {"returncode": null, "schedules": ["197"], "timeout": 90}}}

Warning differences: {}
