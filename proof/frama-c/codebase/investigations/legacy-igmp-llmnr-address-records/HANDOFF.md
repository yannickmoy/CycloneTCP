# LLMNR IPv4/IPv6 address-record investigation

Both enabled formatter candidates remain unresolved. Each announced218 goals and reached the100-second limit without JSON; no independent primary closure or textual-goal subset is claimed. The fresh actual encoder is188/191 with two termination cuts and one output-initialization cut. No further refinement, retry or production/model change.

reviewed=false; accepted=false; certified=false.

|Schedule|Valid/total|RTE valid/total|
|---|---:|---:|
|primary/dnsEncodeName|188/191|51/51|
|primary/ipIsLinkLocalAddr|23/23|15/15|
|primary/netBufferAlloc|167/180|106/114|
|primary/netBufferAt|43/59|15/21|
|primary/netBufferFree|9/11|0/0|
|primary/osAllocMem|2/3|0/1|
|primary/osFreeMem|2/3|0/0|
|primary/udpAllocBuffer|4/7|2/5|
|evidence/false-llmnrFormatIpv4AddrRecord|0/3|0/0|
|evidence/false-llmnrFormatIpv6AddrRecord|0/3|0/0|
|evidence/modular-proofEarly|36/37|0/0|
|evidence/modular-proofLate|33/43|3/4|
|evidence/modular-proofSuccess|25/46|5/7|
|evidence/modular-proofZeroEncoding|17/26|4/6|
|evidence/ordinary-false-separation|0/1|0/0|

Missing schedules are retained, never certificates:
- primary/llmnrFormatIpv4AddrRecord: exit=wall_timeout, announced=218, JSON=False
- primary/llmnrFormatIpv6AddrRecord: exit=wall_timeout, announced=218, JSON=False
- primary/netBufferSetLength: exit=wall_timeout, announced=369, JSON=False
- evidence/combined-early: exit=wall_timeout, announced=188, JSON=False
- evidence/ordinary-llmnrSendResponse: exit=wall_timeout, announced=1421, JSON=False

The candidate domains and limitations are explicit:

Neither formatter is independently proved: both initial 218-goal schedules reached the 100-second wall limit without JSON. Partial textual prover verdicts are retained as diagnostics, not exported goal inventories or successful subsets. No partition, synthetic report, retry, limit increase or further theorem refinement.

The candidate requires a readable initialized length, an initialized hostname string of at most 24 characters in the captured 25-byte array, offset at least 12, and offset <= SIZE_MAX-strlen-2. The no-wrap restriction is conservative: it also excludes defined very-large-offset failures when the actual encoder returns zero. Overlapping-header appends and other defined alias cases outside the stated separations are excluded.

Active offset <=512 requires conservative writable backing through offset+strlen+recordSize+1. This covers positive-name encoding plus the record, and permits partial encoder writes before its zero return; it can demand bytes beyond512 for calls that actually reject safely after writing only a name or even before writing. It is not a minimal public-API contract. The constructed512-byte late-error caller deliberately challenges this requirement.

Offset >512 admits an unused NULL message, unused IPv6 address and readonly length. The final fixed-record-capacity range admits readonly length and unused counter/address; possible-record offsets require writable length/counter, only counter initialization, typed record fields and initialized readable IPv6 bytes. No whole-interface or whole-output initialization is required. Guarded requirement evaluation, byte versus typed validity, partial writes and returned-local initialization remain model obligations.

Hostname/length separation from the conservative tail preserves later reads and error-length posts. Counter separation is guarded. IPv6 input may overlap the old counter or other already-consumed input storage outside the tail; the address post uses the prestate. Native counter/source overlay is a captured packed GCC/ABI observation, not a universal effective-type/provenance theorem. IPv4 numeric byte relation is restricted to the captured little-endian profile.

Actual dnsEncodeName and its original general C/H contract, loops and assertions remain unchanged. Its fresh188/191 result leaves loop_variant_decrease_part5, part6 and encode_ensures_part3 open. Dependent target/caller goals do not close these termination and output-initialization cuts. No initialized-result or byte bridge, strengthened helper/provider, or successful replacement is introduced.

Actual UDP/IP allocation, buffer access/resize/allocation/free, noRTOS memory and link-local source units are loaded. The explicitly scheduled helper list is not complete SendResponse callee closure: ipAllocBuffer and memPoolAlloc, for example, are actual loaded bodies without separate schedules here. Original netBufferSetLength/netBufferFree/ipIsLinkLocalAddr C/H contract differences remain unchanged and audited; no generic successful allocator/send contract is assumed.

Actual SendResponse has a separate source-bound WP diagnostic: real allocator NULL branch, question/header formatting, address-list selection, both formatter callsites, ignored formatter and SetLength returns, final host-order count conversion, real downstream send/free boundaries. It is not native-executed or proved a defined general network path. Existing unresolved caller requirements and helper/model cuts remain visible.

Captured profile: LLMNR responder/client and both IP families enabled, hostname24, message512, IPv4 address-list1 and IPv6 list3, noRTOS. TRACE_INFO and dnsDumpMessage expand empty in this profile without any tool/provider substitution. Disabled-family preprocessing shows the actual NO_ERROR/no-input-read body separately, not enabled-body proof. With stable ordinary inputs and each address selected once, the source-level size expression12+26+4+40+3*52=238 is not a caller proof; allocator/separation/stability obligations remain. Direct capacity-boundary witnesses are not demonstrated SendResponse failures.

Native original and candidate each have589 explicit primary calls:576 matrix,6 readonly early,4 partial-field/name-only,2 ordinary512-byte boundaries,1 IPv6 source/counter alias. Matrix totals are198 successes,108 first-capacity failures,270 later failures and156 zero-encoder successes. Each variant also has20 direct encoder checks and2 reachable early false-post aborts. These are finite captured GCC/ABI observations under UBSan, with real memcpy and actual bodies. They do not prove the padded-tail ACSL theorem or ordinary SendResponse; no protocol-valid response or full public-caller coverage claim.

The nine native hostnames include empty/invalid labels and 24-byte names; a separate helper-only64-byte label tests partial writes followed by zero and is outside the embedded-hostname domain. Zero encoding does not cause a formatter error; fixed record fields can overwrite the partial name, and bytes beyond the updated logical length may remain changed. These local formatting observations do not establish public network reachability or authorize a production fix.

Independent WP, modular callers, finite actual-body Eva/From and combined saved-context results remain separate. Dead/conditional/Unknown properties and From clauses are retained literally. Effective candidate-precondition rejection does not automatically identify required storage or a production defect. Some negative fixtures violate multiple requirements. Early false witnesses do not establish consistency of the entire active typed domain.

Full original/candidate preprocessing and selected definition identities are retained; token comparison is string/comment aware and raw differences remain separate. Three selected definitions are selection/linkage counts, not universal execution. Grouping by original translation unit retains its actual declaration prefix and bindings without interposition. Strict whole-TU outcomes are recorded separately. Selected builds retain -Wno-unused-parameter; fixture syntax also allows unused variables and unused-but-set variables. No format-warning suppression. netBufferFree and osFreeMem have no direct object-access RTE goals; their nonempty call-obligation schedules remain separate from any callee closure.

Setup1 failed on ACSL implicit array-to-pointer conversion, before proof. Setup2 only adds explicit hostname casts and passes21 diagnostics; candidate1/failed logs remain immutable. The preexecution native expected encoder0 count198 was corrected to156 after root enumeration, with exact archived driver/diff/map lineage. No native run used the erroneous oracle. Root72652->a29a50 approval preceded all substantive phases.

All751 installed share files,27856 native system/compiler headers, source/config/argv and six executables are frozen per phase. This is not a full OS/runtime-image freeze. Typed only; all skipped checks, model warnings and raw failures remain. No Bytes acceptance, model repair, assumed initialization/allocator/provider, executable production change or cryptographic analysis.

|Finite context|Selected property statuses|From statuses|
|---|---|---|
|evidence/eva-proofEarly|{'Valid': 166, 'Dead': 429}|{'Valid': 3}|
|evidence/eva-proofLate|{'Dead': 417, 'Valid': 183, 'Unknown': 1}|{'Valid': 5}|
|evidence/eva-proofSuccess|{'Dead': 329, 'Valid': 273, 'Unknown': 9}|{'Valid': 5, 'Unknown': 6}|
|evidence/eva-proofZeroEncoding|{'Dead': 423, 'Valid': 167, 'Unknown': 3}|{'Valid': 4, 'Unknown': 3}|
|evidence/ordinary-proofOrdinaryCapacity|{'Dead': 514, 'Valid': 76, 'Invalid or unreachable': 2}|{'Dead': 7}|

There are 8 effective intended precondition controls and 2 unresolved controls. Named false-post WP goals, successful-stage Eva rejections and native early aborts are classified separately. Actual complete reports have strict boolean passed iff Valid, unique(goal,behavior) and complete four-field keys. All seven CSV fields, literal continuations, statuses and duplicate multiplicities are retained. The read-only fresh-output validator accepts genuine solver/status/missing-report variance without fabricating goals.

The previous1,596-file DNS Message/Record seal is rehashed unchanged.31 policy and15 feature tests pass. Every closed capture and exact historical driver version is available. Full source/annotation/helper/native identities and raw commands are in result-llmnr-address-records.json and completed.json.

Replay from snapshot/CycloneTCP: TASK/full_share_freeze.py wraps TASK/baseline.py for a new baseline. Then TASK/run_frozen.py --baseline BASE --out OUT -- python3 TASK/candidate-2/DRIVER --run BASE --out OUT. Fixed drivers are replay.py, evidence.py and native_replay.py, in that order. TASK/replay_validator.py --baseline BASE --primary PRIMARY --evidence EVIDENCE --native NATIVE --reference TASK/replay-expectations.json is read-only and has no central-queue/history/test dependency. The exact three-line generated config include-root relocation is separately verified against its included file and raw dependency hashes; all other headers remain exact. No next lease started.
