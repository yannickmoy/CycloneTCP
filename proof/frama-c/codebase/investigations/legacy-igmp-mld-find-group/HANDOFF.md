# MLD first active matching group lookup

Partial functional investigation; no general API or libc implementation certificate. reviewed=false; accepted=false; certified=false.

|Schedule|Valid/total|RTE valid/total|
|---|---:|---:|
|primary/mldNodeFindGroup|32/51|9/13|
|primary/mldNodeProcessListenerReport|6/16|4/13|
|primary/mldNodeSendUnsolicitedReport|3/9|1/6|
|evidence/combined-inactive|8/16|0/0|
|evidence/combined-prefix|8/17|0/1|
|evidence/false-mldNodeFindGroup|0/2|0/0|
|evidence/modular-proofAlias|3/5|1/1|
|evidence/modular-proofCompareDifferent|2/7|0/0|
|evidence/modular-proofCompareEqual|2/7|0/0|
|evidence/modular-proofDuplicate|2/4|0/0|
|evidence/modular-proofFirst|2/4|0/0|
|evidence/modular-proofInactive|21/23|0/0|
|evidence/modular-proofNoMatch|2/4|0/0|
|evidence/modular-proofPrefix|2/4|0/0|
|evidence/modular-proofReadonly|2/4|0/0|
|evidence/ordinary-false-separation|3/5|1/1|

Missing schedules, not certificates:
- primary/mldNodeStateChangeEvent: exit=wall_timeout, announced=805, JSON=False

Domains and limitations:

Functional lookup, memory/frame/termination/dependency investigation only. No general MLD, public receive/state-change/send, libc implementation, network or protocol certificate. Independent target, unchanged ordinary callers, modular contexts, actual Eva/From, saved contexts and native finite observations remain separate. No aggregate closure or missing-JSON proof is claimed.

Measured enabled IPv6/MLD profile has eight group slots, four source slots, 16-byte packed IPv6 address and no RTOS. TRACE_INFO expands empty in this profile, but Find and ListenerReport do not call a logger. No disabled-family or other slot-count result is transferred.

The candidate existential stop lies in0..8. Every earlier state is readable initialized; only earlier active rows require all16 address bytes and all16 query bytes readable initialized. Earlier rows must not match. Stop8 represents complete no-match; a smaller stop is active and equal with its state and operands readable initialized. This uniquely describes the first reached matching row; suffix states/addresses after it are unconstrained. All-inactive allowsNULL query and uninitialized address bytes; no-match reaches all eight states. No blanket context/table initialization, separation or writability is required.

Pointer formation/containing-object validity is distinct from payload initialization. The contract does not establish those obligations merely by writing field predicates. Actual code reads state before operands and breaks at the first matching active row. Actual ipv6CompAddr expands to real16-byte memcmp. Original local-no-non-escaping libc C contract and MemCmp axiomatic model are consumed unchanged, including object_pointer/validity/initialization and indirect input dependencies. No libc body theorem, initialized-return bridge, byte-to-typed initialization bridge or successful provider is introduced.

Target assigns result is normalized by Frama-C to assigns nothing for memory. No general explicit From input set is provided. First-match and no-match posts use Pre predicates. One loop carries bounds, NULL result before match, remaining existential stop, previous no-match, local assigns and finite variant. Typed struct-to-character casts, logic memory labels, union handling, helper termination/default clauses, skipped alignment/function-pointer checks and Why3 translation failures remain visible. Valid individual obligations do not close schedules with open preservation/helper/post/RTE cuts.

Exactly one private matched C/H contract, four global predicates and one located loop change. Four original caller/adjacent helper contracts remain byte-identical: ListenerReport, SendUnsolicitedReport, StateChangeEvent and MatchGroup. MatchGroup is adjacent retained source, not a dependency or separately certified provider. Production files and executable tokens remain unchanged.

Actual ListenerReport reads compatibility before message, so V2 can return withNULL message. V1 checks multicast then Find, and only the first matching DELAYING row clears flag and becomesIDLE; pseudoHeader and length are unused. Actual StateChangeEvent copies interface before lookup and later reaches creation/send/timer logic. Actual SendUnsolicitedReport calls Find before its send/timer branches. These general original callers remain independent diagnostics with scoped call and source obligations; no callback/send closure is assumed.

Nine modular/actual contexts cover all-inactive, first partial, later mixed prefix, earliest duplicate, no-match, readonly, exact-object address alias, and equal/different libc-interface comparisons. Two actual ListenerReport contexts are additional caller observations. Finite From properties and conditional saved inactive/prefix WP are separate from independent Find. Comparison-context success uses the installed libc specification rather than proving its implementation.

Seven intended requirement controls preserve missing reports, Unknown labels and earlier alarms. Effectiveness requires exit0 plus exact named invalid Eva alarm bound to source call/CSV file+line+callee+label and no earlier alarm. False-post efficacy additionally requires the exact false clause and non-bottom target final state; subsequent pruning is separate. Named false WP, actual-body false Eva, false-separation WP and native abort are separately accounted. A rejected candidate precondition alone is not a storage-defect theorem.

Native per view914 direct Find calls:18 sparse/readonly/exact-object-alias cases,768 mask/layout cases and128 single-byte mismatch cases. Fifty actual ListenerReport calls comprise two partial early returns and48 initialized first-match cases; the latter execute48 nested Find calls, separate from direct counts. One reached false-post abort per view follows a real readonly all-inactive Find return. These are finite captured GCC/UBSan observations, not universal contract consistency, protocol-validity or public receive-path coverage.

Partial native fixtures inspect only initialized reached fields and leave suffix storage uninitialized. Whole-context byte-frame comparisons occur only in initialized fixtures after actual byte copies; they are captured ABI/padding observations, not a formal whole-object initialization theorem. Exact-object alias cases pass the actual embedded IPv6 address, without struct-overlay casts. The readonly context is cast to the unchanged nonconst API but the selected body performs no writes.

Native extraction retains the actual declaration/global prefix once and two verbatim selected definitions from mld_node_misc.c. Source has no file-scope static/const/volatile definitions to duplicate. Two selected definitions are linkage counts, not universal execution. Real libc memcmp is used; no interposition or replacement services. Whole-TU strict misc compilation rejects an existing signed/unsigned comparison in unrelated FindSrcAddr; the selected definitions are compiled strictly with only unused-parameter allowance, without sign-compare suppression. Raw preprocessing equality, token identity and indentation normalization remain distinct.

Original15-second automatic baseline is a timeout diagnostic. Candidate1 positive/false annotation parses passed but setup1 stopped at native missing-braces fixture initialization. Approved candidate2 changes only17 {{0}} to {0} spellings in three fixtures, keeping zero address values and partial context/suffix inputs. Setup2 completes22 diagnostics:20 exit0 and two retained whole-TU misc sign-compare rejections. All original bytes and closed failures remain. No substantive retry/refinement is performed.

Every substantive and auxiliary phase captures source/transitive headers/configurations, six resolved tools, all751 installed share files including driver/gen files and27856 native header files. This is not a full OS/runtime-image freeze. Generated config relocation is allowed only for the exact five-line IPv6/MLD include-root pattern with included-file hash bound. Seven literal CSV fields, continuations, statuses and multiplicities are retained; genuine solver/status/missing-report variance is recorded separately from semantic key equality. Closed outputs and metadata are fsynced before publication. Prior NS recovered-seal limitations remain intact and are not retroactively repaired.

|Finite context|Selected statuses|From statuses|
|---|---|---|
|evidence/combined-inactive|{'Valid': 13, 'Unknown': 5, 'Dead': 150, 'Partially proven': 3}|{}|
|evidence/combined-prefix|{'Dead': 142, 'Unknown': 7, 'Valid': 18, 'Partially proven': 3}|{}|
|evidence/eva-proofAlias|{'Dead': 142, 'Unknown': 6, 'Valid': 21}|{}|
|evidence/eva-proofCompareDifferent|{'Dead': 159, 'Valid': 5, 'Unknown': 1}|{}|
|evidence/eva-proofCompareEqual|{'Dead': 159, 'Valid': 5, 'Unknown': 1}|{}|
|evidence/eva-proofDuplicate|{'Dead': 142, 'Unknown': 7, 'Valid': 18}|{}|
|evidence/eva-proofFirst|{'Dead': 142, 'Unknown': 6, 'Valid': 19}|{}|
|evidence/eva-proofInactive|{'Valid': 13, 'Unknown': 5, 'Dead': 150}|{}|
|evidence/eva-proofNoMatch|{'Dead': 142, 'Unknown': 7, 'Valid': 18}|{}|
|evidence/eva-proofPrefix|{'Dead': 142, 'Unknown': 7, 'Valid': 18}|{}|
|evidence/eva-proofReadonly|{'Dead': 150, 'Unknown': 5, 'Valid': 12}|{}|
|evidence/ordinary-proofReportEarly|{'Dead': 161, 'Valid': 4}|{}|
|evidence/ordinary-proofReportMatched|{'Dead': 128, 'Valid': 33, 'Unknown': 6}|{}|

0 effective intended precondition controls; 7 ineffective/missing. False WP, reached Eva and native abort remain separate. Strict nonempty schedules use boolean passed iff Valid and unique two/four-field identities.

Prior1,069-file NS seal is unchanged;31 policy and15 feature tests passed under contemporaneous capture. Replay: run_frozen.py with candidate-2/replay.py, evidence.py and native_replay.py, using --run BASE --out FRESH. Read-only validator: replay_validator.py --baseline BASE --primary PRIMARY --evidence EVIDENCE --native NATIVE --reference TASK/replay-expectations.json. No queue/history/test dependencies in fresh validation. No later lease started.
