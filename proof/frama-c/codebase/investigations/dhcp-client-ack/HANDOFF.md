# Repaired DHCP ACK investigation

Self-reviewed local submission; reviewed, accepted and certified remain false. Full ACK safety and functional closure remain unresolved. The repaired T2 scalar expression and finite actual-body observations are separate results.

## Exported schedules

| Selection | Valid / exported |
| --- | --- |
| proof-01/independent | incomplete: exit -9, timeout True |
| proof-01/logical-helper | 38/48 |
| proof-01/physical-helper | 61/61 |
| proof-01/getter-helper | 149/151 |
| proof-01/endian-helpers | 4/4 |
| proof-01/state-helper | 40/52 |
| proof-01/clock-helper | 2/2 |
| proof-01/lock-helpers | 12/12 |
| proof-01/length-helper | 24/24 |
| proof-01/at-helper | 43/59 |
| proof-01/t2-arithmetic | 3/3 |
| proof-01/load32-arithmetic | 13/14 |
| proof-01/modular-callers | incomplete: exit -9, timeout True |
| proof-01/combined-proofAckMismatch | incomplete: exit -9, timeout True |
| proof-01/combined-proofAckZero | incomplete: exit -9, timeout True |
| proof-01/combined-proofAckDispatch | incomplete: exit -9, timeout True |
| proof-01/ordinary-dispatcher | 25/65 |
| proof-01/false-target | incomplete: exit -9, timeout True |
| proof-01/false-wrapped-t2 | 0/1 |
| proof-01/missing-requirements | incomplete: exit 1, timeout False |
| inventory-01/qed-independent | incomplete: exit -9, timeout True |
| context-proof-01/independent | incomplete: exit -9, timeout True |
| context-proof-01/logical-helper | 34/44 |
| context-proof-01/modular-callers | incomplete: exit 1, timeout False |
| context-proof-01/false-target | incomplete: exit -9, timeout True |
| context-proof-01/missing-requirements | incomplete: exit 1, timeout False |
| context-proof-01/combined-proofAckMismatch | 179/187 |
| context-proof-01/combined-proofAckZero | incomplete: exit -9, timeout True |
| context-proof-01/combined-proofAckParent | incomplete: exit -9, timeout True |
| context-proof-01/combined-proofAckDispatch | 165/176 |
| context-proof-01/combined-proofAckInitializedMismatch | incomplete: exit 1, timeout False |
| context-proof-01/combined-proofAckInitializedZero | incomplete: exit 1, timeout False |
| context-inventory-01/qed-independent | incomplete: exit -9, timeout True |

## Native observations

- native-01/original: checks=20507 acks=3521 naks=958 receives=672 parse_callbacks=576 state_callbacks=288 registry_deliveries=2 reference_mismatches=0.
- native-01/view: checks=20507 acks=3521 naks=958 receives=672 parse_callbacks=576 state_callbacks=288 registry_deliveries=2 reference_mismatches=0.

## Scope and limitations

The complete ACK API remains unresolved. The candidate protects the actual early NIC/index/xid reads and offers conditional no-write/exit claims for transaction mismatch or zero offered address. It deliberately does not pretend that its incomplete forward behavior validates MAC/options/output storage, arbitrary callbacks, lifetime, or subsequent state changes. Native readonly-forward, driver-clearing and lock-clearing controls, if they reach their intended accesses, are admitted unsafe candidate-domain holes, not successful rejected-input controls. The candidate is not suitable for acceptance as a full API precondition.

ACK calls logical and physical NIC helpers on the same cached original interface, stores their results separately, and reads the index before checking the transaction ID. An xid mismatch therefore cannot make interface/netContext unread. Sparse early-return fixtures remain legitimate source paths but hit the existing physical helper's stronger writable whole-interface/pool storage and initialization requirements. Those requirements were not silently propagated into ACK. The original logical `compared_zero` assertion, installed memcmp semantics and actual MAC constant definition remain independently relevant; an invalid assertion or Dead successor is not caller coverage. Initial formal units omitted actual core/ethernet.c while native included it. The one supplement adds that unchanged unit, uses program-initialized globals for finite fixtures, adds two explicitly aggregate-initialized local instances, and changes WP grouping to unsplit/pruned at the same limits. These axes are documented together without attributing improvements to one axis or aggregating incompatible goal identities. No target/helper contract, statement assertion, actual C body or installed model changes in that supplement.

The repaired default T2 expression `(lease / 8) * 7 + ((lease % 8) * 7) / 8` is checked independently against mathematical floor(7*lease/8), including the unsigned-width boundary. Its scalar proof is not an ACK initialization, packet, output-frame or callback theorem. Infinite lease still uses the actual separate branch. The native oracle was updated from the historical wrapped expectation to uint64 arithmetic; exact old/new fixture diffs and source repair are retained. The false wrapped-result conjecture is a distinct negative control and must be classified from its actual export.

The parse callback follows server-ID and lease-option guards and may mutate the cached option payload, yiaddr, context state and interface/driver fields. ACK subsequently reads lease through the cached option, reruns other getters, writes through cached interface/index, reads physical NIC driver MTU, copies cached server ID, rereads yiaddr, samples the real volatile clock, then rereads state and invokes actual ChangeState. Concrete callback matrices do not establish preservation for arbitrary callbacks. No lock-pointer or clock equality guarantee was invented. The actual volatile helper has no residual statement contract. No successful network/allocator/backend provider is substituted.

C/H/private target and ChangeState annotation texts match in the views, while current public-first declarations can retain weak `terminates false` after merging. NIC definition/private prototype matching is explicitly not public C/H synchronization; existing nic.h remains unchanged. Parsed effective interfaces, their ordering, all warnings, the logical assertion cut and stronger physical helper domain are archived. Missing termination goals do not establish termination; a Valid termination obligation for the effective predicate `false` is vacuous and also supplies no termination guarantee. The annotation patch is a reviewable view delta, not a standalone production-ready contract patch. Its ACK logic and private prototypes are supplied by the mapped preinclude; adopting public headers would change include/contract order and requires a separate synchronization and replay. Typed union, packed fields, byte/copy/returned-pointer initialization and memcmp/LOAD32 gaps qualify helper/target counts. No Bytes result is used.

The original and annotation-view native bodies are token-identical and their preprocessing is byte-identical. Full Wall/Wextra syntax fails existing unused parameters in the target translation unit. The separately declared native build profile keeps format, incompatible-pointer and implicit-function diagnostics strict with no warning-suppression flags; all consumed units and native dependencies are captured. That narrower warning profile must not be reported as a successful full-Wall build. Real public dispatcher/UDP registration and actual no-RTOS bodies appear in finite native cases. Companion NAK calls are finite observations only, not a second independent target or contract closure. The native Packet fixture places a flexible-array DHCP header before explicit tail storage using the measured GNU C layout; sizeof/ABI assertions and successful sanitizer runs are not an ISO C flexible-array/effective-type theorem.

Formal caller/combined results are tied to the exact saved entry contexts and real helper obligations. Initial library-entry Eva generates large raw globals; all are retained. The supplemental program-entry states are narrower than arbitrary library globals. Finite From and all seven literal CSV fields, including multiline continuations and duplicates, are retained. Considered-valid, Dead and Invalid rows remain distinct from independent Valid obligations. A complete helper export under a stronger contract does not repair an invalid caller requirement or an unsafe broader target domain.

False and missing-requirement controls are not successful merely because they fail to prove: timeout, translation error, missing selected property and discharged intended violation remain separately classified. Candidate-only sanitizer controls bind the first diagnostic source/hash/line and actual read/write evidence. Missing width/region is left unknown; a trailing fixture assertion is ineffective as a memory control. The explicit parse callback abort proves only reaching that boundary. No remote/network-reachability conclusion is drawn from any mutation fixture.

Every separate setup/proof/native phase captures source, headers, generated config, actual argv, resolved tools, all 751 installed share inputs and 32,376 SDK files before/after. The automatic baseline has no native SDK fingerprint; no retroactive claim is made. Full captures do not mean a whole-host/Python-package freeze. Fixed wall120s/prover1s/par1 limits are unchanged. Nonzero/timeout/empty or malformed JSON exports are diagnostic, never successful schedules. Exact two- and four-field goal keys and boolean Valid results are checked. The initial 4,400-goal split schedule remains separate from the supplemental grouping.

Preparation errors are retained: the initial wrong queue-schema lookup and resulting absent baseline launcher failed before analysis; the first parsed-interface reader did not recognize Frama-C's `struct _NetInterface` spelling and failed under stable inputs; a fresh narrow reader correction closed separately. No prior sealed task is rewritten. This batch uses the repaired snapshot and fresh analysis rather than old saved states. The applied T2 repair is reconciled with `fixes/dhcp-runtime-boundaries-20261228`. The related `fixes/dhcp-pending-callback-profile-findings.md` mainly covers logging lifetime and does not explicitly enumerate ACK driver/lock mutation. The dedicated local `findings/ACK_CALLBACK_REQUIREMENTS.json` records these historical ACK observations for coordinator index reconciliation. They are candidate-domain/API ownership requirements, not asserted new production vulnerabilities or mandatory blanket callback-safe code fixes. All submitted reviewed/accepted/certified flags remain false; self-review is separate.

The first final validator/render classified setup negative-parse syntax checks as runtime abort boundaries. Their original outputs are retained; a fresh reader filters exact native control names and the second preview supersedes only that reporting classification. No analysis, native or test was repeated.

## Runtime controls

- native-01/negative-ack-null-context: excluded ACK entry-domain control; first intended site matched=True.
- native-01/negative-nak-null-context: NAK companion runtime control; no ACK-domain inference; first intended site matched=True.
- native-01/negative-ack-null-message: excluded ACK entry-domain control; first intended site matched=True.
- native-01/negative-nak-null-message: NAK companion runtime control; no ACK-domain inference; first intended site matched=True.
- native-01/negative-ack-null-interface: excluded ACK entry-domain control; first intended site matched=True.
- native-01/negative-nak-null-interface: NAK companion runtime control; no ACK-domain inference; first intended site matched=True.
- native-01/negative-ack-null-netcontext: excluded ACK entry-domain control; first intended site matched=True.
- native-01/negative-nak-null-netcontext: NAK companion runtime control; no ACK-domain inference; first intended site matched=True.
- native-01/negative-ack-readonly-forward: admitted unsafe ACK forwarding domain; not rejected precondition; first intended site matched=True.
- native-01/negative-nak-readonly-forward: NAK companion runtime control; no ACK-domain inference; first intended site matched=True.
- native-01/negative-ack-clears-driver: admitted unsafe ACK forwarding domain; not rejected precondition; first intended site matched=True.
- native-01/negative-nak-clears-interface: NAK companion runtime control; no ACK-domain inference; first intended site matched=True.
- native-01/negative-nak-bad-index: NAK companion runtime control; no ACK-domain inference; first intended site matched=True.
- native-01/negative-state-clears-lock: admitted unsafe ACK forwarding domain; not rejected precondition; first intended site matched=True.
- native-01/negative-parse-abort-sentinel: explicit abort-only callback boundary, no memory/normal-return proof; first intended site matched=False.

## Replay

Use a matching CycloneTCP/sibling source root. Generate a fresh diagnostic profile using run_baseline.py --assets --out. Run primary/run_ack.py and context-candidate/run_ack.py with explicit --run, --assets, --out and --phase setup/proof/native; launch.py supplies the full SDK capture. Context native fixtures and bodies are unchanged; native was run once per original/annotation variant under the primary inputs. Never load a historical saved state into a fresh source run. Fixed limits are 120 seconds wall, one second per prover and one analyzer/prover job.

The read-only final-tools/validate_replay_final.py accepts --baseline, repeated --phase, --assets and a fresh --out; it checks current captures, independently reconstructed ordered argv, nonempty successful exports, bool verdicts, exact two/four-field keys, full CSVs and actual native controls. It does not rerun analyses or tests and permits genuine solver variance.

All first 31 policy and 15 feature tests ran after substantive captures. Prior task seals were rehashed. DHCP getter and NAK are the next planned separate units; native NAK companions do not preempt their independent investigation.
