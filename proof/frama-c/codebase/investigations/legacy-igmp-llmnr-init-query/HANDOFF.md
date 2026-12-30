# LLMNR Init/Query bounded investigation

This is a scoped candidate investigation, not general initialization/query closure. Readonly exhausted-table Init and <=16-byte/zero-chunk Query have explicit helper/caller/model limitations. No primary/helper/source theorem retry or refinement. A separately reviewed pre-analysis fixture recovery and actual native dependency correction retain initial failures; no provider/model or production executable changes.

reviewed=false; accepted=false; certified=false.

|Schedule|Valid/total|RTE valid/total|
|---|---:|---:|
|primary/dnsCompareName|61/84|29/44|
|primary/dnsParseName|93/106|24/30|
|primary/ipv4CreateMulticastFilterEntry|88/88|20/20|
|primary/ipv4FindMulticastFilterEntry|34/34|10/10|
|primary/ipv4JoinMulticastGroup|120/123|25/26|
|primary/llmnrResponderInit|42/43|5/6|
|primary/netBufferAt|43/59|15/21|
|primary/netBufferGetLength|24/24|9/9|
|primary/udpRegisterRxCallback|155/156|22/23|
|evidence/false-ipv4JoinMulticastGroup|9/10|0/0|
|evidence/false-llmnrResponderInit|3/4|0/0|
|recovery/combined-proofInitPartial|5/5|0/0|
|recovery/modular-proofInitPartial|7/15|4/6|
|recovery/modular-proofInitReadonly|5/6|0/0|
|recovery/ordinary-false-separation|0/1|0/0|

Missing schedules are retained, never certificates:
- primary/llmnrProcessQuery: exit=4, announced=None, JSON=False
- evidence/false-llmnrProcessQuery: exit=4, announced=None, JSON=False
- evidence/modular-proofInitPartial: exit=1, announced=None, JSON=False
- evidence/modular-proofInitReadonly: exit=1, announced=None, JSON=False
- evidence/modular-proofQueryEmpty: exit=1, announced=None, JSON=False
- evidence/modular-proofQueryName: exit=1, announced=None, JSON=False
- evidence/modular-proofQueryShort: exit=1, announced=None, JSON=False
- evidence/ordinary-false-separation: exit=1, announced=None, JSON=False
- evidence/ordinary-netConfigInterface: exit=wall_timeout, announced=1393, JSON=False
- evidence/ordinary-udpInvokeRxCallback: exit=wall_timeout, announced=54, JSON=False
- recovery/combined-proofQueryName: exit=4, announced=None, JSON=False
- recovery/modular-proofQueryEmpty: exit=4, announced=None, JSON=False
- recovery/modular-proofQueryName: exit=4, announced=None, JSON=False
- recovery/modular-proofQueryShort: exit=4, announced=None, JSON=False

Candidate domains and limitations:

Initial independent Init is42/43 with a returned-local initialization gap and depends on restricted Join120/123 (initialization/frame/readonly-Create cuts). Independent Query exits4 without JSON on Duplicate definition (Definitions.Symbol:IsInit_S238). Three recovered modular Query schedules and combined Query also lack exports; saved-context Init5/5 is a separate finite result. No complete primary certificate or active Query-domain satisfiability is claimed.

Init candidate is only an exhausted IPv4 table with no matching LLMNR address: readable whole-interface storage and initialized address fields, every address nonzero and different from224.0.0.252. Other fields, including counters, IPv6 state and netContext, need not be initialized. Readonly storage and duplicate nonmatching addresses are admitted. It excludes all successful creation, existing matching entries, successful Init and later failure cases.

The new actual ipv4JoinMulticastGroup C/H contract is an explicitly restricted fixed-LLMNR/exhausted-table theorem, not an extension of the original general Join contract. It is independently checked. Actual Find/Create and all their original contracts/loops remain unchanged; Create still requires writable interface even in its full behavior, leaving a call obligation for readonly input. Independent partial Join results and its frame/returned-initialization/callee cuts cannot be imported as complete providers.

Actual initialization joins IPv4, then IPv6, then registers UDP5355. It returns immediately on each error and does not roll back earlier effects. IPv4 Join increments the first matched or created reference count before actual Update, which can inspect socket/IGMP state and hardware hooks. Native reached-update abort observes only the increment, including unsigned wrap fromUINT_MAX to0. It is not a completed Init result, later-failure observation, rollback theorem or network reachability claim. General IPv6/update/registration chaining remains outside primary scope.

Query candidate admits zero chunks with arbitrary offset, or a nonempty descriptor with offset<=sum and remaining length<=16. GetLength reads count/lengths before subtraction. Short modulo length<12 avoids At and every packet/pseudoheader/interface input. Larger modulo lengths reach actual At; a range spanning chunks is rejected before that chunk address is read. No physical backing is inferred from wrapped logical length.

For zero chunks and nonzero offset, subtraction may wrap and reach At; actual At loops zero times and returns NULL. Its retained general specification nevertheless requires offset<=SIZE_MAX-length, an open caller obligation for such paths. Original GetLength/At bodies, contracts, assertions and loops are unchanged, with fresh independent schedules. Original udpRegisterRxCallback has its detailed contract only in the C definition and no adjacent public-header contract; that mismatch is retained, independently diagnosed and not repaired or installed as a modular provider. No arithmetic/body/initialization bridge or replacement helper is introduced.

Reached candidate metadata/payload initialization is stronger than actual rejected-range access: the candidate uses original At chunk predicates, and requires whole typed12-byte header initialization on a single containing chunk. The descriptor fixtures leave chunk.size unwritten although actual At never reads it; the original metadata predicate still requires it. Recovered QueryName/ordinary/negative7/8 Eva reaches this rejected helper requirement. Negative7/8 intended bounded_remaining/pseudo_length stay Unknown and ineffective. All active native Query descriptors likewise remain outside this stronger metadata domain; they are not active-domain satisfiability witnesses. Native spanning cases also leave addresses unwritten, and partial pseudo/header domains stay separately qualified. Guarded requirement well-definedness, byte versus typed validity, flexible-array pointer representation, aliases and uninitialized returned locals remain model obligations.

After a contiguous header, Query logs only through genuinely disabled captured TRACE_INFO/dnsDumpMessage macros, then reads pseudoheader length, destination multicast status and source before checking qr/opcode/rcode/qdcount/ancount/nscount. Invalid family or unicast destination can avoid later fields. IPv6 destination classification reads only byte0; a multicast source copies the full IPv6 source object. Interface/UDP/ancillary/param remain unused in the bounded primary domain; no blanket separation is added.

Actual ParseName starts at12/level0. A zero terminator returns pos+1>=13. Compression consumes two bytes after its second-byte and recursive-name checks, returning pos+2>=14. Labels advance through actual bounds/recursion. The original scalar post is result0 or12<result<=length; for length<=16 a nonzero result plus the4-byte question is>=17 with no size_t overflow. Therefore complete-question/class/hostname/UDP/send work is excluded. This arithmetic does not discharge the original general parser memory/termination/recursive obligations.

All nonempty remaining lengths>16 and nonempty offsets>total are excluded, including legitimate17-byte root questions. Original dnsCompareName is separately diagnosed with its unchanged weak contract, not assumed a successful provider. The actual UDP callback caller challenge contains a17-byte IN question and real allocation-NULL branch; the intended bounded_remaining check remains Unknown in the recovered context, while original At metadata initialization is rejected; this is not an effective caller-requirement rejection or a production storage defect. Actual netConfigInterface and udpInvokeRxCallback source-bound schedules remain distinct from constructed finite contexts.

Native original and candidate each execute256 direct positive primary calls (Init10; Query35early+75header+130name+6larger), plus one actual UDP registration/callback-dispatched Query:257 per variant. Init includes one readonly constant, one partially initialized local and eight initialized stale-counter/source-count objects. The actual parser processes label/compression cases within<=16; six direct17-byte cases and the actual callback-dispatched CH question are explicitly outside candidate. Full initialized packet snapshots are checked, alongside named partial fields.

Native has nine abort executions per variant: three direct excluded-service controls, three reached boundaries (actual Join increment, IPv4/IPv6 matching Query to SendResponse), and three reachable false-post assertions for Init/Query/restricted Join. Excluded Update, IPv6Join and SendResponse have exact signatures and always abort; no successful or failing return substitute is used. Actual SendResponse is reserved for another lane and never native-executed here. Abort observations are not ordinary successful public/network behavior.

Twelve actual selected definitions from six original translation units are grouped with their verbatim preprocessed prefixes; source constant unit llmnr_common.c is linked whole with frozen source/config/dependencies, without a separate emitted preprocessing artifact. Full selected-unit original/candidate PP byte and string/comment-aware token identities are retained separately. Pool statics are disabled by the actual profile; no mutable static is duplicated. Selection/linkage counts are not universal execution. UBSan only; packed/union/FAM/char overlays are captured GCC/ABI observations, not portable effective-type/provenance theorems.

Independent helper/primary WP, modular callers, finite actual-body Eva/From and combined saved-context WP remain separate. Combined results load their recorded Eva state and are never summed with independent results. Missing JSON, nonzero exits, selected posts, Dead paths, unknown From and model warnings are not certificates. Controls require successful Eva exit plus intended rejected labels; false WP effectiveness requires the actual named false_control goal(s), not arbitrary unproved goals. Early false witnesses do not establish all active-domain consistency.

The initial initialized FAM unions in entry.c and negative7/8 passed GCC syntax but Frama-C rejected them before analysis. All17 affected invocations remain preserved; initial two combined stages were not invoked because no Eva save existed. A separately reviewed fixture correction uses16/17-byte zero-initialized arrays and typed pointer views, preserving descriptor allocations/NULL branches/lengths and field stores. Explicit full array zero initialization is not a portable equivalence claim about the prior union tail. No primary/helper contract, executable source body or loop changed. Recovered finite contexts and conditional saved-state runs stay separate from initial independent results.

Initial native build failed before any binary ran because swapInt16 was omitted. The separately reviewed native driver adds the actual original Common/cpu_endian.c:swapInt16 definition/prefix/dependencies without changing native fixtures/oracles. Original whole-TU IPv4 sign-compare rejection in unselected ipv4FindSrcAddr is retained separately from strict selected-definition compilation; no warning suppression or production change is introduced.

Fresh diagnostic baseline had both primary wall timeouts at15seconds and inner exit1; it is not proof. An earlier wrapper preflight named a nonexistent Why3 config and failed before capture/analysis invocation; exact argv/error/correction metadata is preserved. Baseline2 generated the actual config; every substantive phase explicitly freezes that header, Why3 and both target/native command inputs. All18 setup checks passed before root exact-map execution approval.

Captured profile retains enabled LLMNR responder/client, IPv4/IPv6, Ethernet/tagging, IPv4 filter4/IPv6 filter8, fixed noRTOS and unchanged models. Undefined trace-level identifiers evaluate0 in the original preprocessor and produce empty trace/dump macros; this is profile behavior, not a no-op logger provider. Enabled logging or alternate-family profiles are not proved. All751 installed share files,27856 native headers and six resolved executables are frozen; this is not a full OS/runtime-image freeze. Typed only, no Bytes acceptance, model repair, production executable edit or cryptographic analysis.

|Finite context|Selected property statuses|From statuses|
|---|---|---|
|recovery/combined-proofInitPartial|{'Dead': 454, 'Valid': 116}|{'Valid': 4}|
|recovery/eva-proofInitPartial|{'Dead': 454, 'Valid': 114}|{'Valid': 4}|
|recovery/eva-proofInitReadonly|{'Dead': 504, 'Valid': 65, 'Invalid or unreachable': 2}|{'Dead': 9, 'Valid': 1}|
|recovery/eva-proofQueryEmpty|{'Dead': 452, 'Valid': 93, 'Unknown': 2, 'Invalid or unreachable': 2}|{'Valid': 1, 'Dead': 1}|
|recovery/eva-proofQueryName|{'Dead': 470, 'Valid': 80, 'Unknown': 8, 'Invalid or unreachable': 2}|{'Valid': 1, 'Dead': 1}|
|recovery/eva-proofQueryShort|{'Dead': 466, 'Valid': 66, 'Unknown': 16}|{'Valid': 1}|
|recovery/ordinary-proofOrdinaryDispatch|{'Dead': 411, 'Valid': 167, 'Unknown': 12, 'Invalid or unreachable': 2}|{'Valid': 6, 'Dead': 1}|

There are 8 effective intended precondition controls and 4 unresolved controls. Every completed report has strict boolean passed iff Valid, unique(goal,behavior) and complete four-field keys. All seven CSV fields, literal continuations, statuses and duplicate multiplicities are retained. The read-only fresh-output validator accepts genuine solver/status/missing-report variance without fabricating goals. Its only generated-directory exception is the observed autoIpChangeState/__fc_builtin_macros.h/exact builtin-directory pattern; normalization preserves every other field in each row; comparison enforces non-status keys and multiplicities while genuine status variance is recorded separately.

The prior838-file LLMNR Records seal is rehashed unchanged.31 policy and15 feature tests pass. All closed captures and semantic bytes are available; the audit result excludes its own still-active capture, which closes afterward and is separately checked before seal. Full source/annotation/helper/native identities and raw commands are in result-llmnr-init-query.json and completed.json.

Replay from snapshot/CycloneTCP: TASK/full_share_freeze.py wraps TASK/baseline.py for a new baseline. Then TASK/run_frozen.py --baseline BASE --out OUT -- python3 TASK/candidate-1/DRIVER --run BASE --out OUT. Initial drivers are candidate-1/replay.py, candidate-1/evidence.py and candidate-1/native_replay.py (retained failed link), in that order. Recovery uses recovery-1/replay.py, then native-2/native_replay.py, each separately wrapped. TASK/replay_validator.py --baseline BASE --primary PRIMARY --evidence EVIDENCE --recovery RECOVERY --native-initial INITIAL_NATIVE --native NATIVE --reference TASK/replay-expectations.json is read-only with no queue/history/test dependency. Exact generated-config include-root relocation is bound to the included config hash and raw native header hashes. No next lease started.
