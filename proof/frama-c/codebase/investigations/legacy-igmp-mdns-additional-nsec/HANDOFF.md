# mDNS Additional and NSEC record investigation

Bounded zero/short Additional and first-capacity-error NSEC attempt; no general API, helper or public-caller certificate. reviewed=false; accepted=false; certified=false.

|Schedule|Valid/total|RTE valid/total|
|---|---:|---:|
|primary/dnsEncodeName|188/191|51/51|
|primary/dnsParseName|93/106|24/30|
|primary/mdnsCheckDuplicateRecord|884/890|213/218|
|primary/swapInt16|2/2|0/0|
|primary/swapInt32|2/2|0/0|
|evidence/combined-additional-empty|587/587|0/0|
|evidence/false-mdnsCheckDuplicateRecord|20/21|0/0|
|evidence/false-mdnsEncodeName|184/189|0/0|
|evidence/false-mdnsResponderGenerateAdditionalRecords|24/36|0/0|
|evidence/modular-proofMeasure|7/23|0/0|
|evidence/modular-proofNsecReadonly|5/10|0/0|
|evidence/ordinary-false-separation|0/1|0/0|

Missing schedules, not certificates:
- primary/mdnsCompareName: exit=wall_timeout, announced=306, JSON=False
- primary/mdnsEncodeName: exit=wall_timeout, announced=1238, JSON=False
- primary/mdnsResponderFormatNsecRecord: exit=wall_timeout, announced=651, JSON=False
- primary/mdnsResponderGenerateAdditionalRecords: exit=wall_timeout, announced=1507, JSON=False
- evidence/false-mdnsResponderFormatNsecRecord: exit=wall_timeout, announced=49, JSON=False
- evidence/modular-proofAdditionalEmpty: exit=1, announced=None, JSON=False
- evidence/modular-proofAdditionalReadonlyContext: exit=1, announced=None, JSON=False
- evidence/modular-proofAdditionalShort: exit=1, announced=None, JSON=False
- evidence/modular-proofDuplicateUnused: exit=1, announced=None, JSON=False
- evidence/modular-proofNsecPartial: exit=1, announced=None, JSON=False
- evidence/ordinary-mdnsResponderParseQuestion: exit=wall_timeout, announced=1196, JSON=False
- evidence/ordinary-mdnsResponderProcessQuery: exit=wall_timeout, announced=1377, JSON=False

Domains and limitations:

Initial restricted Additional/NSEC functional formatting, memory, frame and dependency investigation only. No general API, DNSSEC authenticity/security, ordinary network caller, active duplicate or accepted encoding certificate. Independent target/helpers, modular callers, actual Eva/From, saved contexts and finite native tests remain separate. Missing/interrupted exports are not proof; no partition or historical-helper aggregate.

Captured enabled AdditionalRecords, dual-family profile: IPv4slots1/IPv6slots3, hostname bound32/storage33, size_t64, uint_t/int_t32, packed header12/resource10, little endian, noRTOS, logical message limit1232. Disabled-feature cases are not transferred. Actual production bodies and features remain unchanged.

Additional reads context.ttl before header counters. Zero-count case permits unused response.length and all unused context/header fields, but ancount/arcount must be writable: final same-value assignments are actual stores. Nonzero-count candidate requires initialized length<=12, with arbitrary host-order16-bit counters. Descriptor.header is separated from the two write fields because it is reread. No blanket context/buffer separation or whole-object/padding initialization; no preservation post for potentially aliased context.ttl or descriptor.length.

Question failure breaks only the question loop, then resource traversal still runs. Actual dnsParseName guard is pos>=sizeof(DnsHeader) && pos<length: initial pos12 with length<=12 returns0, and a restarted pos0 also returns0 without reading header bytes. The original parser retains its general guarded requirements, result/termination and unconditional From clauses; independently scheduled gaps remain. Final saved ancount uses uint_t, counter sums undergo actual promotion and final subtraction/addition and uint16 assignment remain actual-source obligations.

Additional active paths and accepted records are outside the primary domain. Record pointer is formed before fixed extent checking; class/cacheflush and A/AAAA/SRV determine actual generators/NSEC. Positive versus zero versus negative address counts differ. Helper errors are ignored, then live rdlength is reread and final arcount absorbs appended ancount before ancount restoration. General alias/mutation/progress/wrap and ordinary ProcessQuery/ParseQuestion/Tick caller boundaries are not proved.

NSEC primary requires initialized hostname through NUL within readable33-byte storage, both signed address counts, readable initialized descriptor/header/counts and length; all header counts zero; 1232<length<=SIZE_MAX-strlen(hostname)-8. Readonly context/header/descriptor are admitted. This is a conservative first-capacity-error domain, conditional on fresh actual zero-count Duplicate and NULL-output hostname-measurement obligations. No write-capable message backing is required in this domain. Earlier helper success is not a provider.

NSEC actual source performs Duplicate before count/length reads. False duplicate builds an8-byte zero bitmap, then positive A/AAAA counts yield trimmed length0/1/4. It measures owner, checks first capacity, writes owner then checks fixed-header capacity, writes type/class/TTL/cacheflush then checks next-name/window/bitmap capacity, writes self-name/bitmap/rdlength, increments ancount then length. Zero bitmap and zero encodings are preserved actual behavior, not silently rejected or repaired. First/second/third errors have different prior writes; length/count preservation is not untouched-byte preservation. General duplicate, success, later errors, aliasing and unsigned wraps remain outside primary scope.

Four matched private C/H contracts and five added loops only. Original DNS encoder/parser/name comparator, endian, four address generator/formatter and ProcessQuery/ParseQuestion C/H contracts are retained, including any mismatches and unresolved fallback clauses. Actual general helper schedules and fresh restricted Duplicate/measurement schedules are independent evidence. Missing measurement export or open helper/RTE/loop/return/frame/init goals remain cuts; no successful provider, statement assumption bridge or initialization repair.

Seven finite modular/actual contexts include zero/short/readonly Additional, partial/readonly NSEC, zero-count Duplicate with unused strings/data/length and NULL measurement. Actual saved AdditionalEmpty context is separate from independent proof. Constructed ordinary append challenges retain actual callocNULL and deliberately violate the bounded primary contracts. Original ProcessQuery/ParseQuestion WP schedules are general caller diagnostics, not closure or network reachability. Candidate precondition rejection alone does not establish an actual required-storage defect.

Native per view495 direct primary calls:336 NSEC byte/capacity matrix,81 first-error partial/readonly,42 zero/short Additional,20 active Additional and16 NSEC first/duplicate calls. Seven direct helper checks and four reached false-post aborts are separate; dynamic nested calls are not counted. Thirteen selected actual definitions and eight whole-TU strict checks are selection/linkage counts, not universal execution. UBSan only.

Native matrix uses3 valid owner names,4 signed count pairs,7 offsets,2 cacheflush values and2 TTLs; independent finite byte oracles distinguish72 success/96 first/80 second/88 third failures and20 zero-bitmap successes. Backing1400 initialized bytes is distinct from logical1232; non12 offsets are initialized byte/capacity cases, not structurally valid complete packets. Partial cases read only reached initialized fields. Duplicate second calls initialize only hostname and leave counts unused, explicitly outside the primary count domain.

Active Additional finite cases use actual address generators/formatters, legacy TTL cap/cacheflush and stale/negative counts; six ignored capacity-error observations preserve precise partial bytes. SRV cases deliberately have initialized zero-length rdata and are not protocol-valid SRV records. No synthetic backend/provider, network reachability or general contiguous-buffer theorem. Equal-value Additional counter checks do not claim no writes. No invalid-pointer or size_t-wrap native execution.

Native extraction retains each original TU declaration/global prefix once and verbatim selected bodies; actual libc and no interposition. Raw full preprocessing hashes/diffs, indentation normalization and string/comment-aware tokens remain distinct. Packed/cast fixture storage is a captured GCC/little-endian ABI observation, not portable effective-type/provenance proof. No mutable static source definitions are duplicated. Partial frames avoid unread bytes.

Preparation history is explicit: candidate1 passed21 zero-goal diagnostics. A mistaken source-order rationale claimed offset0 restart could read earlier header bytes; candidate2 added an unnecessary restart_guard and changed fixtures/control, then passed21 diagnostics. Reading the actual retained parser guard disproved that rationale. Candidate1 unchanged was selected for all substantive phases; candidate2 is unused narrower diagnostic history, not a safety fix. No third candidate, setup1 retry or production change. The producer string-path hash typo was corrected in an unexecuted version before its single invocation; exact versions/diff remain.

Setup1 wrapper stdout was empty during both before/after captures, then filled only after capture closure. Current stdout differs from that captured version; exact existing generation1.log empty bytes were already present in both manifests and are bound separately. No historical narrative was reconstructed and no current-log unchanged claim is made. Later wrapper/map stdout lies outside the task root and closed copies/hashes are preserved.

Every planned negative control remains present even when intended status is Unknown/missing. Efficacy requires successful stage exit and rejection of the intended named requirement/false post; unrelated failures and missing JSON do not count. Scalar false-separation, named false WP, actual Eva and finite native false witnesses are separate. Early witnesses do not establish all active Typed domains are satisfiable.

All751 installed Frama-C/Why3 share files, native compiler/system header roots, six resolved tools, source/config/private inputs and actual argv are captured before/after phases. This is not a full OS/runtime-image freeze. Typed only; warnings and unsupported checks remain explicit. All seven CSV fields/statuses/continuations/multiplicities and genuine solver variance remain; exact generated-config include-root relocation is separately bound. No broad path normalization.

|Finite context|Selected property statuses|From statuses|
|---|---|---|
|evidence/combined-additional-empty|{'Valid': 111, 'Dead': 854}|{'Valid': 2}|
|evidence/eva-proofAdditionalEmpty|{'Valid': 104, 'Dead': 854}|{'Valid': 2}|
|evidence/eva-proofAdditionalReadonlyContext|{'Dead': 853, 'Valid': 104}|{'Valid': 2}|
|evidence/eva-proofAdditionalShort|{'Dead': 827, 'Valid': 133}|{'Valid': 3}|
|evidence/eva-proofDuplicateUnused|{'Dead': 877, 'Valid': 76}|{'Valid': 1}|
|evidence/eva-proofMeasure|{'Dead': 835, 'Valid': 119, 'Unknown': 2}|{'Valid': 1, 'Unknown': 1}|
|evidence/eva-proofNsecPartial|{'Dead': 785, 'Valid': 174, 'Unknown': 3}|{'Valid': 2, 'Unknown': 2}|
|evidence/eva-proofNsecReadonly|{'Dead': 785, 'Valid': 171, 'Unknown': 3}|{'Valid': 2, 'Unknown': 2}|
|evidence/ordinary-proofOrdinaryAdditional|{'Dead': 920, 'Valid': 71, 'Invalid or unreachable': 2}|{'Dead': 4}|
|evidence/ordinary-proofOrdinaryNsec|{'Dead': 915, 'Valid': 39, 'Invalid or unreachable': 2}|{'Dead': 1}|

16 effective intended precondition controls; 0 ineffective/missing. Named false-post WP, exit0 Eva and native aborts remain separate. Actual nonempty successful schedules have strict passed iff Valid booleans and unique two/four-field identities. All seven CSV fields, continuations, statuses and multiplicities are retained; genuine solver/status/missing-report variance remains explicit.

Previous1,078-file RecordIterators seal rehashed unchanged.31 policy and15 feature tests passed under a separate contemporaneous capture. Replay uses explicit fresh baseline and phase paths through run_frozen.py and candidate-1/replay.py, evidence.py, native_replay.py. Read-only replay_validator.py --baseline BASE --primary PRIMARY --evidence EVIDENCE --native NATIVE --reference TASK/replay-expectations.json has no central-queue/history/test dependency. The generated three-line config relocation is bound to the exact included config; other headers remain exact. No later lease started.
