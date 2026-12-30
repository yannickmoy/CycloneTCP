# Repaired MLD legacy and V2 query investigation

Local unreviewed worker submission; reviewed/accepted/certified=false. No production executable/model changes.

Initial accepted-query domains remain unresolved: legacy633/V2 4153 announced,100s/noJSON. Distinct early-only results below must not be read as accepted-query closure.

Full candidate scope:
- legacy: Source reject before any other pointer. Accepted query requires valid address or zero, readable initialized delay, mode<=1 and all8states inactive; context writable and separate from message/pseudo/volatileclock only on accepted branch. Length ignored. No group address/netContext bytes read in quiet domain. Timer fields-only frame and posts remain callee/model obligations.
- v2: Source rejects before context; context mode<2 before length/message; short28 before address; address before count; extent28+16*n before responsecode. Accepted requires raw maxRespCode0, stopped general timer and initialized netContext pointervalue. General query skips groups/sourcearrays despite arbitrary advertisedn andlogical extent; specific admits only8inactive states. Full physical sourcearray validity not required in this scoped path, no malformed backing inferred safe on active paths.
- scope_restrictions: Accepted legacy activegroups or modechange excluded. AcceptedV2 runninggeneral timer, maxcode1..65535 and active specificgroups excluded. Zero-delay code1..200 also excluded by narrower0 requirement. Public callers, other enumvalues, alias frames and actual helper requirements remain open. No fullAPI closure.
- helpers: Fresh inactive-onlyMatch and zero-argumentRandom replace original C/H clauses; independently rerun. Actual netStartTimer/netTimerRunning/swapInt16 preserved. netTimerRunning header bare vs C spec retained. Original clock declaration+definition have no contract; independent actual inlineClock Start schedule separate.
- profile: 8groups4sources,MLD_TICK_INTERVAL200,OS_SYSTICKS_TO_MSidentity,littleendian,noRTOS,undefinedMLDtrace; no features silently disabled.
- clock: Modular Query calls consume unchanged general netStartTimer contract; independent inline helper is separate evidence, not assumed result-initialization bridge. Volatile ticks may vary; no equality claim to pre/post sample.
- source_corrections: Generation1 conditional#endif reader failure; generation2 bare netTimerRunningH inventoryfailure; generation3 tool-only correction. All12viewbytes identical across generations; no semantic refinement.

Distinct early refinement:
Distinct narrower domain; not equivalent frame weakening. Legacy only rejected source, no context/message reads. V2 rejected source or old mode or short header; context read-only/partial mode only on accepted source. Removes all address/count/accepted storage/delay/quiet/clock/separation requirements because their corresponding reached domains are excluded. All message pointees and context fields other than reached mode unused. Retains actual source-macro guard, initialized reached source bytes and legal pointer argument values.
Every valid-source legacy query including invalid address. Every valid-source mode>=2 V2 call with length>=28 including invalid-group,malformed-count,general/quiet-specific legitimate accepted paths. Broader initial candidate/native/ordinary diagnostics remain separate.

Exact separate schedules:
- primary/actual-clock-netStartTimer: 13/13, RTE 4/4
- primary/mldGetRandomDelay: 13/13, RTE 2/2
- primary/mldNodeMatchGroup: 38/38, RTE 7/7
- primary/mldNodeProcessListenerQuery: incomplete/missing export; announced [633]
- primary/mldNodeProcessListenerQueryV2: incomplete/missing export; announced [4153]
- primary/mldNodeProcessMessage: 5/24, RTE 2/4
- primary/netStartTimer: 11/14, RTE 2/3
- primary/netTimerRunning: 4/4, RTE 2/2
- primary/swapInt16: 2/2, RTE 0/0
- evidence/combined-proofGeneral: incomplete/missing export; announced [2921]
- evidence/combined-proofLegacyQuiet: 273/280, RTE 0/0
- evidence/false-mldGetRandomDelay: 1/2, RTE 0/0
- evidence/false-mldNodeMatchGroup: 3/4, RTE 0/0
- evidence/false-mldNodeProcessListenerQuery: 1/7, RTE 0/0
- evidence/false-mldNodeProcessListenerQueryV2: 12/27, RTE 0/0
- evidence/false-separation-wp: 1/2, RTE 0/0
- evidence/modular-proofGeneral: incomplete/missing export; announced []
- evidence/modular-proofInvalidAddress: incomplete/missing export; announced []
- evidence/modular-proofLegacyQuiet: 17/30, RTE 3/4
- evidence/modular-proofMatchInactive: 11/11, RTE 0/0
- evidence/modular-proofOldReadonly: 9/17, RTE 0/0
- evidence/modular-proofRandomZero: 7/7, RTE 0/0
- evidence/modular-proofShort: 19/19, RTE 0/0
- evidence/modular-proofSourceReject: 24/24, RTE 0/0
- evidence/modular-proofSourcesShort: incomplete/missing export; announced []
- evidence/modular-proofSpecificQuiet: incomplete/missing export; announced []
- early/combined-proofShort: 206/206, RTE 0/0
- early/combined-proofSourceReject: 24/24, RTE 0/0
- early/false-mldNodeProcessListenerQuery: 5/7, RTE 0/0
- early/false-mldNodeProcessListenerQueryV2: 23/27, RTE 0/0
- early/mldNodeProcessListenerQuery: 452/452, RTE 161/161
- early/mldNodeProcessListenerQueryV2: 828/828, RTE 250/250
- early/modular-proofOldReadonly: 10/12, RTE 0/0
- early/modular-proofShort: 14/14, RTE 0/0
- early/modular-proofSourceReject: 13/13, RTE 0/0

Controls: 19 effective Eva records; 7 named false WP rejection records; 5 ineffective records. Exact raw source/first-alarm/target-exit bindings retained.

Native: per view1109 restricted direct calls,17 broader active direct calls,2 actual dispatcher calls;12expected abort executions. No early-native rerun. Eleven selected actual functions/6source prefixes; no execution-universality or public network claim.

Limitations:
- Both accepted-query independent attempts timed out at100s: legacy633 and V2 4153 announced goals with noJSON. Missing reports are not certificates or exact goal inventories. No aggregate partition or full-domain closure claim.
- Original dispatcher5/24 and private finite callers remain separate. Existing general clock-free modular netStartTimer11/14 is distinct from actual-clock-inline13/13, which retains original executable C/H. The zero-goal inlined AST contains no statement contract; the separate WP JSON binds generated RTE obligations. No additional post-WP printed AST was exported. No initialization bridge, clock substitution or volatile-sample equality postcondition.
- Fresh inactive Match38/38 and Random(maxDelay0)13/13 are restricted helper specifications, not general helpers. TimerRunning4/4 and swap16 2/2 freshly checked. Reused helper annotations alone do not close remaining primary/caller cuts.
- Original TimerRunning public H is a bare prototype while C retains a contract. Full source front merges the actual definition, modular callers consume the matched private query declarations. No globally installed scope restriction or public helper contract repair.
- Accepted quiet-specific V2 still requires a writable containing context in the full candidate even though that selected body writes nothing; legitimate readonly accepted calls are excluded. Early mode/short contexts remain readable-only.
- Full V2 caller fixtures retain Undefined array-size errors for the actual flexible-array header type; Eva/native observations are separate. No fake typed extent, initialized-return premise or array-model repair added to obtain schedules.
- Early refinement is a different theorem, with accepted/body paths excluded by its requirements: legacy rejected source only; V2 rejected source/oldmode/shortlength only. It excludes legitimate valid-source legacy invalid-address and all complete-header V2 calls, including harmless invalid addresses or malformed counts and accepted general queries. No initial/native proof transfer.
- Native exact actual bodies execute finite initialized/partial cases under captured GCC/ASan+UBSan. Numeric mode0 and arbitrary addresses are ABI/functional observations, not protocol-valid network traffic. Header-only V2 with advertised logical source extents is safe only along selected no-source-read paths; it is not a general backing extent theorem.
- Four excluded native services abort only. All direct/reached sentinels, false-post and self-separation abort markers are distinct from positive evidence. Reached compatibility-change abort does not itself observe prior timer writes or a completed transition; source ordering remains source evidence. Selected11 actual definitions include linked but potentially unused RemainingTime/decoder bodies, not universal execution coverage.
- General-query Eva uses the actual installed memcmp specification, whose logic-function term is unsupported by Eva. It explores the nonzero branch, marks the quiet loop invariant Invalid (stopping propagation), then reports a general running post Invalid and From Unknown. These are retained model/cut observations, not a production defect or completed accepted-query certificate. Saved-context outcomes remain conditional on this pruning history.
- Readonly-global initializer-model and union/char-pointer/typed field limitations are preserved. Unsupported alignment/function-pointer guard notices remain; Typed outcomes do not establish all-platform safety. No Bytes acceptance, model/source/provider change or increased limit.
- Effective controls require exact named source row/first alarm and non-bottom target return for false posts/separation. Blank target return blocks and earlier alarms conservatively remain ineffective. Domain rejection can exclude a legitimate call rather than expose a C defect. Named false WP goals are counted separately.
- Full751 installed shares+nativeSDK/resolvedtools/config/source/siblings contemporaneously frozen, not complete OS/shared-library image. Literal seven-column CSV rows/continuations/multiplicity and raw hashes preserved; narrow builtin directory normalization does not erase genuine status variance.

Generation1 conditional#endif contract reader failure and generation2 bare TimerRunning header inventory failure preserved. Freshcandidate3 only inventory reader changes,12 viewbytes equal;candidate4 addsfinitefixtures.47source/profile plus26fixture diagnostics. Original C-only TimerRunning contract remains bare in public header. One distinct early-only refinement removes accepted-query domain, sevenparse checks. Its first inline preflight reader rejected a wrapped early_scope label before plan/analysis creation; missing-plan wrapper log preserved, corrected launch performs the first actual schedules. No early native rerun. Read-only audit1 failed at the zero-goal inline-body comparison because its brace extractor omits the final newline retained in the stored body. All C/H/parsed hashes matched and capture closed unchanged. Audit2 checks the exact extracted body plus one newline against the unchanged stored body; no proof/native/test/reader rerun.

Policy31+feature15 tests passed under contemporaneous capture.
candidate3/replay.py --run fresh-baseline/run --out fresh-primary; candidate4/evidence.py and native_replay.py for full finite evidence; early1/early_replay.py for distinct early-only evidence. Wrap every phase with full_share_freeze.py and exact generatedconfig/Why3/native/WP/runner pins. Read-only replay_validator.py takes explicit --run/--primary/--evidence/--native/--early/--out and optional --expect. Strict goal/property identities/current argv/native reconstruction enforced, genuine solver/status/missing-report variance preserved.
