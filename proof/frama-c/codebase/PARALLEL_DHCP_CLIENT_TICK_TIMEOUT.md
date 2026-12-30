# Parallel DHCP client timer dispatch and configuration timeout

Both functions remain reviewed=false, accepted=false and certified=false. Tick91/91 is contract-relative: the ten ordinary state-handler bodies remain unfinished. CheckTimeout remains incomplete in both the primary and bounded quiet domains. No general scheduler, callback, clock-stability or network theorem follows. Fresh coordinator schedules appear below.

Tick returns for NULL, otherwise reads state once and dispatches ten actual handlers; its default branch writes only state=INIT. The primary requirements allow partial context initialization, and do not require running, interface validity or handler storage. INIT with a NULL interface and a readonly BOUND context are admitted unsafe forward cases, not successful precondition-rejection controls.

CheckTimeout samples the actual volatile clock before even reading its callback pointer. A nonnull callback causes deadline fields to be read before the done flag. The primary candidate requires readable done storage whenever that callback is nonnull, although a concrete future deadline may leave it unused; initialization is not globally assumed. This conservative storage restriction excludes some legitimate unused-field calls. The may-fire domain lacks completed done-initialization, callback validity, lock/interface, write, lifetime and postcallback guarantees. Primary CheckTimeout exported31/45 with11/23 runtime checks.

The sole bounded refinement adds tickQuiet or timeoutQuiet as a requirement. Tick is NULL/default only; timeout is NULL callback or initialized nonzero done. It preserves unused lock/interface pointers, arbitrary nonzero done values and unsigned deadlines, but excludes all ordinary Tick states and legitimate nonnull-callback future returns with an unused uninitialized done flag. Bounded results are Tick91/91 with3/3 runtime checks and CheckTimeout32/45 with15/23. Callback-path, lock, termination and exit obligations remain open. No further refinement or increased limit is used.

A firing timeout unlocks using current netContext, then rereads callback and interface, relocks through reread netContext, and writes done after callback return. It does not recheck the deadline or restore mutated fields. Reentry before that final write can invoke a callback twice; setting done or clearing the callback before reentry prevents the second invocation in the finite native controls. These examples do not impose purity, non-reentrancy or lifetime assumptions on arbitrary applications.

The worker has47 nonempty reports,154 actual command arrays and23 complete Eva/From report sets. Ordinary ten-handler393 and affected three-handler170 goal groups each timed out at120seconds without JSON. Clock2/2, no-RTOS locks12/12, Reset77/77 and State35/47 are separate current-source helper results with their own domains. Primary false Tick0/12 becomes bounded10/12 solely because ten ordinary states are excluded; the NULL/default false obligations remain unproved. Timeout false0/1, same-field separation0/1 and false wider-deadline0/1 remain weak controls, not consistency certificates.

The timeCompare extraction checks actual unsigned32-bit addition/subtraction followed by the captured int32_t cast. For now0/startUINT32_MAX/delay1, the wrapped deadline is zero and expired, unlike a wider sum. It is not a chronology theorem or a production-bug claim. Setting systemTicks at fixture entry does not constrain a later volatile sample. Formal Selecting/Probing initialization and future-timeout done checks remain Invalid or unreachable; the primary firing fixture's final conjunction is Unknown. Native fixed-clock results do not discharge these gaps.

The separate scheduler fixture calls actual netTick with explicitly initialized local network/interface storage, all11 enabled counters assigned, only DHCP due and all6 timer callbacks NULL. Its modular30/35 report has two Typed union-unsoundness warnings and skipped function-pointer checks and remains diagnostic. Separate actual-body Eva has113 Valid and648 Dead selected rows, one Valid From and no selected Unknown/Invalid rows. Dead services and handlers are not coverage. The fixture proves neither arbitrary scheduler inputs nor native whole-network behavior; the original scheduler body and exact macro profile are independently bound.

Each original/candidate native build in each phase completes31,199 checks,1,057 ticks,4,494 timeout calls,4,529 actual clock calls,1,539 callbacks,one state callback,768 bounded reentries and1,281 wider-formula differences. All ten actual handlers execute stated branches, with zero network and RNG dispatches in positive runs. Native compiler instrumentation records actual function entries and has auxiliary fixture writes; it is separate from production frames. Nine sanitizer controls expose invalid/readonly pointers and callback lifetime/lock failures; one application callback and four link-only IPv6 backend bodies abort explicitly. None supplies a fabricated successful service. General native cases may lie outside the bounded domain.

All33 original/candidate C/H token streams match. Target raw preprocessing bytes match separately. C/H/private target and state contracts, actual clock and existing helper contracts are checked. Original NIC declaration mismatches remain without a new bridge. Complete seven-column property reports preserve every multiline continuation and round-trip to the original bytes; selected JSON is lossless in this batch.

Six inner captures cover declared project/task/profile/tool inputs and all751 installed share files. Separate outer captures cover32,376 native SDK/toolchain files for bounded proof/native only, including include search roots and actual compiler subtools. Primary and already-completed parse phases retain their explicit native-header capture gap. The first wrapper failed before child execution on an absent optional LTO plugin; the corrected wrapper records that absence, and no LTO is requested. This is not a hermetic OS, runtime-library or Python-module freeze. Prior12,841 and primary541 evidence guards pass. No production C/H or installed models change. Integration requires31 policy and15 feature tests. See [worker handoff](parallel-dhcp-client-tick-timeout/WORKER_HANDOFF.md), [coordinator audit](parallel-dhcp-client-tick-timeout/coordinator-review.json) and [machine record](parallel-dhcp-client-tick-timeout-results.json).

Fresh coordinator replay matches all47 completed goal inventories and statuses, the two missing exports, warnings, and native observations. All70 raw CSV comparisons retain840 otherwise-identical generated-builtin rows with different temporary directories, plus repeated two-versus-ten Considered-valid declaration rows for the uncalled dhcpv6GetOption header from the captured historical snapshots. Its body is not loaded. All seven raw fields and multiplicities remain recorded; these declaration differences are not target proofs. The bounded SDK captures have different shell PATH strings, with every recorded resolved tool/subtool, SDK file and other captured environment field equal. Child command relocation adds an explicit assets directory equal to the worker script-directory default; script bytes and recorded Python match. No environment-wide identity is claimed.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| primary/false-separation | 0/1 | 0/0 |
| primary/missing | 7/33 | 0/1 |
| primary/reset-helper | 77/77 | 29/29 |
| primary/proofTimeoutDone | 14/18 | 0/0 |
| primary/independent-dhcpClientTick | 91/91 | 3/3 |
| primary/fixture-callback | 5/5 | 1/1 |
| primary/proofTickSelectingQuiet | 13/17 | 0/0 |
| primary/proofTimeoutFuture | 13/17 | 0/0 |
| primary/clock-helper | 2/2 | 1/1 |
| primary/dhcpClientTick-false-post | 0/12 | 0/0 |
| primary/dhcpClientCheckTimeout-false-post | 0/1 | 0/0 |
| primary/state-helper | 35/47 | 10/20 |
| primary/proofResetManual | 17/17 | 0/0 |
| primary/time-compare-arithmetic | 2/2 | 0/0 |
| primary/ordinary-handlers | No JSON; announced 393 | Unavailable |
| primary/proofStateHelper | 9/10 | 0/0 |
| primary/proofTimeoutNullCallback | 8/11 | 0/0 |
| primary/proofTickNull | 6/7 | 0/0 |
| primary/false-wide-deadline | 0/1 | 0/0 |
| primary/no-rtos-helpers | 12/12 | 2/2 |
| primary/proofTickProbingFuture | 15/19 | 0/0 |
| primary/proofTickInitStopped | 7/11 | 0/0 |
| primary/proofTimeoutFires | 21/26 | 0/0 |
| primary/proofTickInvalid | 9/10 | 0/0 |
| primary/independent-dhcpClientCheckTimeout | 31/45 | 11/23 |
| bounded/false-separation | 0/1 | 0/0 |
| bounded/missing | 14/37 | 0/1 |
| bounded/proofTimeoutDone | 17/19 | 0/0 |
| bounded/proofNetTickInvalid | 30/35 | 0/0 |
| bounded/independent-dhcpClientTick | 91/91 | 3/3 |
| bounded/fixture-callback | 5/5 | 1/1 |
| bounded/proofTickSelectingQuiet | 16/18 | 0/0 |
| bounded/proofTimeoutFuture | 15/18 | 0/0 |
| bounded/clock-helper | 2/2 | 1/1 |
| bounded/dhcpClientTick-false-post | 10/12 | 0/0 |
| bounded/dhcpClientCheckTimeout-false-post | 0/1 | 0/0 |
| bounded/proofResetManual | 17/17 | 0/0 |
| bounded/time-compare-arithmetic | 2/2 | 0/0 |
| bounded/affected-handlers | No JSON; announced 170 | Unavailable |
| bounded/proofStateHelper | 9/10 | 0/0 |
| bounded/proofTimeoutNullCallback | 11/12 | 0/0 |
| bounded/proofTickNull | 7/8 | 0/0 |
| bounded/false-wide-deadline | 0/1 | 0/0 |
| bounded/no-rtos-helpers | 12/12 | 2/2 |
| bounded/proofTickProbingFuture | 18/20 | 0/0 |
| bounded/proofTickInitStopped | 10/12 | 0/0 |
| bounded/proofTimeoutFires | 23/27 | 0/0 |
| bounded/proofTickInvalid | 10/11 | 0/0 |
| bounded/independent-dhcpClientCheckTimeout | 32/45 | 15/23 |

Only exported JSON schedules count as proof evidence; Primary and bounded scopes have explicit independent phase lineage; no missing report is counted.

Goal outcome differences: {}

Stage status differences: {}

Warning differences: {}
