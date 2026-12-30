# DHCPv6 relay server socket: fresh repaired-snapshot investigation

Self-reviewed local handoff; reviewed, accepted and certified remain false. General and exhausted-table scopes remain distinct. The target and required helper/model/caller obligations are unresolved.

| Selection | Valid / exported | Classification |
| --- | --- | --- |
| proof-01/general-independent | 93/122 | initial general API diagnostic |
| proof-01/independent | 432/433 | independent contract-relative candidate; helper/model gaps retained |
| proof-01/allocation | incomplete (exit -9, timeout True) | independent contract-relative candidate; helper/model gaps retained |
| proof-01/open | 20/21 | independent contract-relative candidate; helper/model gaps retained |
| proof-01/udp-port | 57/59 | independent contract-relative candidate; helper/model gaps retained |
| proof-01/reclaim | 75/85 | independent contract-relative candidate; helper/model gaps retained |
| proof-01/registry | 140/141 | independent contract-relative candidate; helper/model gaps retained |
| proof-01/functional-wrappers | 78/79 | independent contract-relative candidate; helper/model gaps retained |
| proof-01/locks-clock | 9/11 | independent contract-relative candidate; helper/model gaps retained |
| proof-01/address-bind | 58/61 | independent contract-relative candidate; helper/model gaps retained |
| proof-01/multicast-create | 63/65 | independent contract-relative candidate; helper/model gaps retained |
| proof-01/modular-callers | 169/174 | independent contract-relative candidate; helper/model gaps retained |
| proof-01/combined-proofExhaustedSparse | 216/216 | combined finite caller context with helper/model cuts |
| proof-01/combined-proofOrdinaryFailure | 214/216 | combined finite caller context with helper/model cuts |
| proof-01/false-target | 16/17 | negative control; no positive theorem |
| proof-01/false-reclaim | 1/2 | negative control; no positive theorem |
| proof-01/missing-requirements | incomplete (exit -9, timeout True) | negative control; no positive theorem |
| refined-proof-01/independent | 432/433 | independent contract-relative candidate; helper/model gaps retained |
| refined-proof-01/allocation | incomplete (exit -9, timeout True) | independent contract-relative candidate; helper/model gaps retained |
| refined-proof-01/open | 20/21 | independent contract-relative candidate; helper/model gaps retained |
| refined-proof-01/udp-port | 61/62 | independent contract-relative candidate; helper/model gaps retained |
| refined-proof-01/reclaim | 103/104 | independent contract-relative candidate; helper/model gaps retained |
| refined-proof-01/locks-clock | 14/14 | independent contract-relative candidate; helper/model gaps retained |
| refined-proof-01/ip-compare | 87/91 | independent contract-relative candidate; helper/model gaps retained |
| refined-proof-01/modular-callers | 169/174 | independent contract-relative candidate; helper/model gaps retained |
| refined-proof-01/combined-proofExhaustedSparse | 247/247 | combined finite caller context with helper/model cuts |
| refined-proof-01/combined-proofOrdinaryFailure | 245/247 | combined finite caller context with helper/model cuts |
| refined-proof-01/false-target | 16/17 | negative control; no positive theorem |
| refined-proof-01/false-reclaim | 1/2 | negative control; no positive theorem |
| refined-proof-01/false-clock | 0/1 | negative control; no positive theorem |
| refined-proof-01/false-mutex | 0/1 | negative control; no positive theorem |
| refined-proof-01/missing-null | 3/12 | negative control; no positive theorem |
| refined-proof-01/missing-unused | incomplete (exit -9, timeout True) | negative control; no positive theorem |
| refined-proof-01/missing-entropy | 11/12 | negative control; no positive theorem |
| refined-proof-01/missing-registry | 10/12 | negative control; no positive theorem |

## Native observations

- native-01/original: 408 target calls (384 success, 24 error), 3 actual RelayStart failure calls, 8627917 checks.
- native-01/view: 408 target calls (384 success, 24 error), 3 actual RelayStart failure calls, 8627917 checks.
- refined-native-01/original: 408 target calls (384 success, 24 error), 3 actual RelayStart failure calls, 8627917 checks.
- refined-native-01/view: 408 target calls (384 success, 24 error), 3 actual RelayStart failure calls, 8627917 checks.

Successful native allocation cases are outside the exhausted candidate; finite observations do not close general network/callback paths.

## Scope, failures and limitations

This is a fresh repaired-snapshot investigation of dhcpv6RelayOpenServerSocket. The original source's general-path diagnostic and the separate exhausted-table candidate have different domains. The candidate requires a DGRAM allocation with every table slot initialized and neither UNUSED nor STREAM; it excludes successful allocation, reclaim, and legitimate unreclaimable STREAM failure cases. It is not a general API contract suitable for installation. No production, installed model, global configuration or shared proof registry was changed.

The target's reached netContext pointer must be readable/initialized, serverSocket writable, and both fields separated from the complete network object and each other. The candidate does not require the unread serverInterface field, descriptor/event fields, socket TCP state, network running flag or interface count to be initialized. Actual UDP lookup still needs guarded DGRAM local ports and nonnull callback ports; all callback values are conservatively initialized even when an earlier match might avoid later reads. Actual RNG wrapper state/entropy and the volatile clock are reached on exhaustion. Whole-network validity and explicit field separation are conservative candidate restrictions; no minimal/general alias theorem is claimed.

The scoped socketOpenEx/socketAllocate/udpGetDynamicPort/tcpKillOldestConnection contracts are new, unfinished candidates independently checked. The target's conditional use of those contracts is not helper closure. Public core-header contracts are deferred only in the private view until complete NetContext types; full C/private declarations are matched. The target's C/H contract matches directly. Three loop annotations are checked obligations, not provider assumptions. Original public-header bytes and every generated source span remain archived. Existing RNG declaration merges, task-function-pointer conversion, library effects, initialization and Typed/Hoare union warnings remain visible.

Actual no-RTOS lock and clock bodies are included. The actual clock has no residual statement contract, and its OS_SYSTICKS_TO_MS conversion remains governed by the measured profile. Full-table non-STREAM search still samples the volatile clock; no clock equality or stability premise was added. netGenerateRandRange/netGenerateRand are investigated only for functional wrapper behavior against the exact existing netGenerateRandBit specification. The primitive body is omitted from formal units and never selected for proof; unchanged native linkage is not a security or randomness claim.

Native first-free allocation and zero-interface successful setup use actual allocation, UDP lookup, two-region socket clear, bind/connect, multicast entry and TTL bodies. These successful calls are outside the exhausted candidate. They test preserved event/descriptor, first-free precedence, ordinary fields and byte frames; they do not prove general callback/lifetime behavior, resource readiness or multicast backend correctness. The actual RelayStart failure path is tested separately with initialized client count and NULL client sockets: cleanup reads these fields even after server allocation fails. Real task creation, successful RelayStart, TCP reclamation and network filter behavior are excluded by named abort-only linkage boundaries, never successful substitutes. Exclusion controls only show the named boundary was reached.

Finite Eva results use actual source bodies and an explicitly assumed primitive functional contract. Valid assertions, Dead successors, unresolved requirements and From clauses are reported separately for the selected main. WP frames do not establish universal dependency or memory-model soundness. A failed, timed-out, empty or absent export is never counted as a complete proof. No prior DHCP/DHCPv6 helper result is promoted into an accepted provider.

Initial metadata launch with a relative script path failed its exact-argv guard before child execution or output creation; its tool-return history is explicitly retrospective. The first strict caller syntax attempts accidentally put the Frama-C modeled libc directory on native include search and failed at __fc_machdep.h; original assets/output remain. Fresh copies use the exact builtin declaration only for GCC syntax and retain the actual installed model for Frama-C. A second pre-proof fixture-only annotation adds the builtin's actual entropy-global write to the fixture frame. Target/helper domains and executable tokens did not change. The first read-only setup audit then failed a whole-file contract-text count because two helpers intentionally shared identical clauses; a fresh reader binds each contract to its named definition/prototype. No substantive analysis was retried for these preparation/reader corrections.

The automatic 15-second baseline is diagnostic and has no SDK fingerprint. Every separate setup/proof/native phase captures the declared source, headers, generated configuration, actual argv, resolved tools, all 751 installed share files and 32,376 SDK/toolchain files. These roots do not freeze the entire host, every dynamically loaded library or all Python modules. libc is explicitly pinned; other runtime-library coverage is limited. Preprocessed bytes differ where recorded; a separate string/comment-aware token comparison preserves executable identity without changing literal contents. All earlier worker handoffs remain historical, unmodified and source-bound.

Initial formal units omit ipCompAddr's definition and consume its existing declaration contract; the two original success assertions do not establish multicast-group contents or that helper's functional behavior. Static review found the missing native definition before the first native build. A distinct native-only source copy adds the exact body, with its source/header/span hashes and both preprocessing comparisons; the initial formal reports are not retroactively called complete-body evidence. Initial combined WP also does not select dhcpv6RelayStart itself: its body is exercised by finite Eva/native callers, while the combined fixture retains its weak-contract cut. Existing source statements do not acquire a frame merely by being included.

The measured DHCPv6 trace macro is undefined and therefore evaluates to zero; only the selected ordinary RelayStart body contains a trace call, disabled in this profile. No enabled logging/RTOS theorem is claimed. Console totals can include automatic termination/exits categories beyond unique exported obligations; only actual exported goal identities are counted, with console differences retained separately.

One substantive refinement preserves every target/helper entry requirement and target postcondition. It separates constant-NULL return dependencies from RNG state effects, adds checked loop-initialization invariants, and gives actual empty no-RTOS locks/fallback clock matching C/H/private frames. The clock frame supplies no sampled-value equality. Actual ipCompAddr is newly included in refined formal units, and refined combined WP selects actual RelayStart as well. These additions remain independently checked obligations, not assumed providers; the target's open initialization check is retained. The initial allocation and missing-requirement wall timeouts are preserved; the latter is split into four actual function selections with fresh exports, not a synthesized aggregate.

All 27 refined setup diagnostics passed. The first refined read-only audit incorrectly matched osGetSystemTime inside an earlier macro instead of its declaration; its exit1 and unchanged-input capture are retained. The next reader anchors the actual void/systime_t declaration and passes. No analyzer/source rerun was used to correct the reader.

Native counters are derived from 384 first-free successes, 24 full-table errors and three ordinary failure cases. Whole network frames exclude RNG bytes and the selected socket; the selected socket's complete byte-clear correctness is not asserted, only its specified field checks and preserved event/descriptor. Four candidate-only invalid-storage controls match actual first fault sites, with short-context READ8 load offset0 versus reported invalid offset7, short-network READ1 offset70 in a one-byte allocation, NULL member access, and readonly serverSocket write offset104 (width not reported). The short-network first frame is inside the unchanged RNG library; this is only an invalid-storage observation, not a primitive defect or security claim. Two abort-only controls reach TCP state-change and IPv6 filter exclusions without normal return.

Missing-requirement fixtures can violate more than one entry clause. Their open call requirements or runtime storage failures do not establish that each individual requirement is necessary, and Valid splits do not make an invalid-input call safe. The initial collective missing-requirement timeout is retained as nonpositive. Refined controls are separate source selections with their own exact goal identities. False properties merging positive declarations remain negative diagnostics; partial valid splits are not a false theorem. Empty no-RTOS bodies and automatic console categories are counted only through actual exported obligations, never by inventing identities for zero-goal functions.

## Controls

- native-01/null-context: excluded entry domain; actual fault attribution required, not external reachability; observed source/boundary match=True.
- native-01/short-context: excluded entry domain; actual fault attribution required, not external reachability; observed source/boundary match=True.
- native-01/short-network: excluded entry domain; actual fault attribution required, not external reachability; observed source/boundary match=True.
- native-01/readonly-context: excluded entry domain; actual fault attribution required, not external reachability; observed source/boundary match=True.
- native-01/excluded-tcp-reclaim: abort-only excluded backend reach; no normal return/backend behavior claim; observed source/boundary match=True.
- native-01/excluded-network-filter: abort-only excluded backend reach; no normal return/backend behavior claim; observed source/boundary match=True.
- refined-native-01/null-context: excluded entry domain; actual fault attribution required, not external reachability; observed source/boundary match=True.
- refined-native-01/short-context: excluded entry domain; actual fault attribution required, not external reachability; observed source/boundary match=True.
- refined-native-01/short-network: excluded entry domain; actual fault attribution required, not external reachability; observed source/boundary match=True.
- refined-native-01/readonly-context: excluded entry domain; actual fault attribution required, not external reachability; observed source/boundary match=True.
- refined-native-01/excluded-tcp-reclaim: abort-only excluded backend reach; no normal return/backend behavior claim; observed source/boundary match=True.
- refined-native-01/excluded-network-filter: abort-only excluded backend reach; no normal return/backend behavior claim; observed source/boundary match=True.
- proof-01/false-target: {"property": "dhcpv6RelayOpenServerSocket_ensures_deliberately_false", "count": 17, "valid": 16, "classification": "false property remains unproved; partial valid splits are not a false theorem"}
- proof-01/false-reclaim: {"property": "tcpKillOldestConnection_ensures_deliberately_false_reclaim", "count": 2, "valid": 1, "classification": "false property remains unproved; partial valid splits are not a false theorem"}
- refined-proof-01/false-target: {"property": "dhcpv6RelayOpenServerSocket_ensures_deliberately_false", "count": 17, "valid": 16, "classification": "false property remains unproved; partial valid splits are not a false theorem"}
- refined-proof-01/false-reclaim: {"property": "tcpKillOldestConnection_ensures_deliberately_false_reclaim", "count": 2, "valid": 1, "classification": "false property remains unproved; partial valid splits are not a false theorem"}
- refined-proof-01/false-clock: {"property": "osGetSystemTime_ensures_deliberately_false_clock", "count": 1, "valid": 0, "classification": "false property remains unproved; partial valid splits are not a false theorem"}
- refined-proof-01/false-mutex: {"property": "osAcquireMutex_ensures_deliberately_false_mutex", "count": 1, "valid": 0, "classification": "false property remains unproved; partial valid splits are not a false theorem"}

## Replay and preservation

Generate a fresh diagnostic profile with run_baseline.py --assets --out. Each selected primary/primary-final/primary-native/refined run_socket.py accepts --run --assets --out --phase setup/proof/native. Use capture_native_sdk.py with the complete task as --assets and fresh inner/outer outputs; follow exact phase lineage in the result. Fixed 120-second wall limit, 1-second prover limit and one analyzer/prover. The original 15-second baseline lacks SDK fingerprint.

final-tools/validate_replay.py is read-only and accepts --baseline, --assets, repeated corresponding --phase and --sdk, and a fresh --out. It reconstructs ordered argv, preserves full CSVs and exact unique goal identities, and permits real solver variance. It runs no analysis, native executable or tests. First 31 policy and 15 feature tests ran after all captures closed. All 17 prior seals and the initial seal are rehashed. No installed model, production executable or shared configuration was changed.
