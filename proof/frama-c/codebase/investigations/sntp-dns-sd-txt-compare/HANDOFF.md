# DNS-SD TXT comparison handoff

Guarded matched C/H TXT contract; reached fields and min byte prefix, unused NULL message, no blanket separation or metadata cap. memcmp-relative functional posts and exact return/frame/dependency obligations, with actual endian helper and external libc specification. No whole-function/model/caller closure inferred.

Reviewed, accepted and certified are false.
Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-dns-sd-txt-compare.json` SHA256 `528c484a2251c5db2ac84cf1d171374842a078e60a7fb03d65f4287439b0a6fc`.
Annotation patch SHA256 `318de692fdff73247ece28af45478bc94399c103413bf87f55dcdc7b88b84c28`.

| Final phase / schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| independent/helper-swap | True | 2/2 | 0/0 |
| independent/helper-false | True | 2/3 | 0/0 |
| independent/target-original | False | incomplete/empty; announced 44 | not established |
| independent/target-full | False | incomplete/empty; announced 207 | not established |
| independent/target-posts | True | 2/7 | 0/0 |
| independent/target-frames | True | 154/154 | 0/0 |
| independent/target-calls | True | 0/12 | 0/0 |
| independent/target-rte | True | 17/30 | 17/30 |
| independent/target-false | False | incomplete/empty; announced 208 | not established |
| independent/target-missingclass | False | incomplete/empty; announced 207 | not established |
| independent/target-missingtype | False | incomplete/empty; announced 207 | not established |
| independent/target-missinglength | False | incomplete/empty; announced 207 | not established |
| independent/target-missingmetadata | False | incomplete/empty; announced 207 | not established |
| independent/target-missingbytes | False | incomplete/empty; announced 207 | not established |
| independent/caller-full-original-dnsSdResponderParseNsRecords | True | 19/44 | 17/42 |
| independent/caller-requires-original-dnsSdResponderParseNsRecords | False | incomplete/empty; announced  | not established |
| independent/caller-full-original-dnsSdResponderParseAnRecord | True | 18/45 | 16/43 |
| independent/caller-requires-original-dnsSdResponderParseAnRecord | False | incomplete/empty; announced  | not established |
| independent/caller-full-scoped-dnsSdResponderParseNsRecords | False | incomplete/empty; announced 60 | not established |
| independent/caller-requires-scoped-dnsSdResponderParseNsRecords | True | 0/16 | 0/0 |
| independent/caller-full-scoped-dnsSdResponderParseAnRecord | False | incomplete/empty; announced 61 | not established |
| independent/caller-requires-scoped-dnsSdResponderParseAnRecord | True | 5/16 | 0/0 |
| independent/fixture-txtClassLow | False | incomplete/empty; announced  | not established |
| independent/fixture-txtEmpty | False | incomplete/empty; announced  | not established |
| independent/fixture-txtShorter | True | 21/31 | 6/12 |
| combined/combined-scoped-txtSwap | True | 4/4 | 0/0 |
| combined/combined-scoped-txtClassLow | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-txtClassHigh | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-txtTypeLow | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-txtTypeHigh | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-txtEmpty | False | incomplete/empty; announced  | not established |
| combined/combined-scoped-txtShorter | True | 138/140 | 0/0 |
| combined/combined-scoped-txtLonger | True | 138/140 | 0/0 |
| combined/combined-scoped-txtEqual | True | 138/140 | 0/0 |
| combined/combined-scoped-txtDifference | True | 138/140 | 0/0 |
| combined/combined-scoped-txtLargeMetadata | True | 138/140 | 0/0 |
| combined/combined-scoped-txtLargeAdvertised | True | 138/140 | 0/0 |
| combined/combined-scoped-txtReadonly | True | 139/140 | 0/0 |
| combined/combined-scoped-txtCallerNull | True | 233/244 | 0/0 |
| combined/combined-scoped-txtCallerNsNull | True | 233/244 | 0/0 |

Finite From statuses below use each context’s Eva export once; helper requirements, inactive behavior and nonterminating/pruned outcomes qualify them.

- independent-Eva/eva-scoped-txtClassLow: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 12; nonterminating text False.
- independent-Eva/eva-scoped-txtClassHigh: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 12; nonterminating text False.
- independent-Eva/eva-scoped-txtTypeLow: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 12; nonterminating text False.
- independent-Eva/eva-scoped-txtTypeHigh: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 12; nonterminating text False.
- independent-Eva/eva-scoped-txtEmpty: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- independent-Eva/eva-scoped-txtShorter: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- independent-Eva/eva-scoped-txtLonger: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- independent-Eva/eva-scoped-txtEqual: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- independent-Eva/eva-scoped-txtDifference: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- independent-Eva/eva-scoped-txtLargeMetadata: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- independent-Eva/eva-scoped-txtLargeAdvertised: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- independent-Eva/eva-scoped-txtReadonly: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- independent-Eva/eva-scoped-txtMissingClass: `{'dnsSdResponderCompareTxtRecord': {'Dead': 7}}`; nonvalid preconditions 14; nonterminating text True.
- independent-Eva/eva-scoped-txtMissingType: `{'dnsSdResponderCompareTxtRecord': {'Dead': 7}}`; nonvalid preconditions 14; nonterminating text True.
- independent-Eva/eva-scoped-txtMissingLength: `{'dnsSdResponderCompareTxtRecord': {'Dead': 7}}`; nonvalid preconditions 14; nonterminating text True.
- independent-Eva/eva-scoped-txtMissingMetadata: `{'dnsSdResponderCompareTxtRecord': {'Dead': 7}}`; nonvalid preconditions 14; nonterminating text True.
- independent-Eva/eva-scoped-txtMissingBytes: `{'dnsSdResponderCompareTxtRecord': {'Dead': 7}}`; nonvalid preconditions 14; nonterminating text True.
- independent-Eva/eva-scoped-txtCallerNull: `{}`; nonvalid preconditions 38; nonterminating text False.
- independent-Eva/eva-scoped-txtCallerNsNull: `{}`; nonvalid preconditions 38; nonterminating text False.
- independent-Eva/eva-scoped-txtSwap: `{'swapInt16': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- independent-Eva/eva-false-txtClassLow: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 12; nonterminating text True.
- independent-Eva/eva-false-txtEmpty: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text True.
- independent-Eva/eva-false-txtDifference: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text True.
- independent-Eva/eva-missingclass-txtMissingClass: `{'dnsSdResponderCompareTxtRecord': {'Dead': 7}}`; nonvalid preconditions 32; nonterminating text True.
- independent-Eva/eva-missingtype-txtMissingType: `{'dnsSdResponderCompareTxtRecord': {'Dead': 5}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 30; nonterminating text True.
- independent-Eva/eva-missinglength-txtMissingLength: `{'dnsSdResponderCompareTxtRecord': {'Dead': 3}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 20; nonterminating text True.
- independent-Eva/eva-missingmetadata-txtMissingMetadata: `{'dnsSdResponderCompareTxtRecord': {'Dead': 3}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 20; nonterminating text True.
- independent-Eva/eva-missingbytes-txtMissingBytes: `{'dnsSdResponderCompareTxtRecord': {'Dead': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 9; nonterminating text True.
- independent-Eva/eva-helperfalse-txtSwap: `{'swapInt16': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text True.
- combined-Eva/combined-scoped-txtSwap: `{'swapInt16': {'Valid': 1}}`; nonvalid preconditions 0; nonterminating text False.
- combined-Eva/combined-scoped-txtClassLow: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 12; nonterminating text False.
- combined-Eva/combined-scoped-txtClassHigh: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 12; nonterminating text False.
- combined-Eva/combined-scoped-txtTypeLow: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 12; nonterminating text False.
- combined-Eva/combined-scoped-txtTypeHigh: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 12; nonterminating text False.
- combined-Eva/combined-scoped-txtEmpty: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- combined-Eva/combined-scoped-txtShorter: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- combined-Eva/combined-scoped-txtLonger: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- combined-Eva/combined-scoped-txtEqual: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- combined-Eva/combined-scoped-txtDifference: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- combined-Eva/combined-scoped-txtLargeMetadata: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- combined-Eva/combined-scoped-txtLargeAdvertised: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- combined-Eva/combined-scoped-txtReadonly: `{'dnsSdResponderCompareTxtRecord': {'Valid': 1}, 'swapInt16': {'Valid': 1}}`; nonvalid preconditions 8; nonterminating text False.
- combined-Eva/combined-scoped-txtCallerNull: `{}`; nonvalid preconditions 38; nonterminating text False.
- combined-Eva/combined-scoped-txtCallerNsNull: `{}`; nonvalid preconditions 38; nonterminating text False.

Completed combined goals are split by function and behavior in the audit. Overlap is recorded, never summed into a certificate.
Observed native positive runs: `{'positive/original-plain': {'stdout': 'MATRIX15096 READONLY2 UNUSED4 ABI_ALIASES2 CALLERS3 CALLER_UNUSED2\nGEOMETRY record10 rclass2 rtype0 rdlength8 rdata10 service248 metadata88 metadataLen216 size_t8\n', 'sha256': '96e78f8bb9341dcc7bb58261f968cc9ad4e45f9ec5a2b587030bc7048b8f9937'}, 'positive/original-sanitized': {'stdout': 'MATRIX15096 READONLY2 UNUSED4 ABI_ALIASES2 CALLERS3 CALLER_UNUSED2\nGEOMETRY record10 rclass2 rtype0 rdlength8 rdata10 service248 metadata88 metadataLen216 size_t8\n', 'sha256': '96e78f8bb9341dcc7bb58261f968cc9ad4e45f9ec5a2b587030bc7048b8f9937'}, 'positive/scoped-plain': {'stdout': 'MATRIX15096 READONLY2 UNUSED4 ABI_ALIASES2 CALLERS3 CALLER_UNUSED2\nGEOMETRY record10 rclass2 rtype0 rdlength8 rdata10 service248 metadata88 metadataLen216 size_t8\n', 'sha256': '96e78f8bb9341dcc7bb58261f968cc9ad4e45f9ec5a2b587030bc7048b8f9937'}, 'positive/scoped-sanitized': {'stdout': 'MATRIX15096 READONLY2 UNUSED4 ABI_ALIASES2 CALLERS3 CALLER_UNUSED2\nGEOMETRY record10 rclass2 rtype0 rdlength8 rdata10 service248 metadata88 metadataLen216 size_t8\n', 'sha256': '96e78f8bb9341dcc7bb58261f968cc9ad4e45f9ec5a2b587030bc7048b8f9937'}}`;28 controls. Source-bound fault categories/geometry are in the native audit.
Policy31 and feature15 tests passed with separate contemporaneous captures. Counts: `{'assets': 7959, 'raw': 7414, 'input_manifests': 40, 'closed_manifests': 40, 'reports': 37, 'prior_verified': 133524}`.

The selected identity is `dns_sd/dns_sd_responder_misc.c:dnsSdResponderCompareTxtRecord:1`, with DNS-SD and mDNS responder support enabled, `DNS_SD_MAX_METADATA_LEN=128`, and `NET_RTOS_SUPPORT=DISABLED`. The measured macro export is authoritative. DNS/MDNS/DNS-SD trace macros absent from that export are not described as explicit zero definitions. The target performs no logging, allocation, callbacks or writes. No source/model/provider change is part of this candidate.

The matched C/H contract follows the actual guard order: class (with cache-flush bit discarded), type, advertised record length, service metadata length, then only the shorter byte prefix. Class/type mismatches permit unused NULL service/message and unused storage. Message is unused throughout. There is no unconditional metadata length cap or full advertised payload requirement: a huge metadata/record length is supported where the actual shorter compared prefix is available. The sixteen requirements concern reached fields, pointer properties and the compared byte ranges, not whole-object initialization or blanket separation. The C library memcmp contract requires the full requested range, even if a particular libc stops at the first differing byte.

`htons(record->rdlength)` in the actual body is retained. The candidate uses the measured equivalent 16-bit endian conversion, and the actual `swapInt16` C/H is checked independently. The target preserves raw nonzero memcmp return values; only class/type differences and equal-prefix length ties return exactly -1/+1. The native oracle compares signs for unequal byte values, not a fictional standardized nonzero magnitude.

The local Frama-C string axiomatic declares logic memcmp and constrains its equality to zero. It has no unsigned lexicographic sign axiom for a nonzero result. Candidate data posts are memcmp-relative return equations; they do not establish the missing general unsigned ordering theorem. Eva reports inability to evaluate that logic function. Unknown return/post/assertion results remain open. Standard libc contracts are explicit assumptions; native real-libc observations are finite and separate. No axiom, successful provider or memory model was modified.

Two bounded dependency refinements were tried. Candidate01 marked compared bytes indirect only; actual From reported direct byte flow. Candidate02 marked them direct only; actual From also reported indirect byte flow because the memcmp result controls equal-prefix handling. Candidate03 lists both categories, while preserving all entry requirements, functional posts, behavior partitions, helper contracts, contexts and executable tokens. These are changed dependency guarantees, not input-domain changes. Initial and intermediate results remain historical; the final independent and Eva→WP passes consume candidate03 afresh. No third refinement or increased limit is permitted for this batch.

The actual helper source set is DNS-SD miscellaneous, mDNS common, DNS common, endian, no-RTOS and debug C, with their actual consumed declarations. The baseline has no generated `interfaces/callee-contracts.c`. Three strategy units are explicitly omitted: `proof/frama-c/strategies.c`, `proof/frama-c/core/strategies.c` and `proof/frama-c/codebase/strategies/dns_parse.c`. Bodies remain available to Eva/From; WP stays modular, without saved-state loading, inlining or bodyless successful providers. All original helper contracts and their unresolved name/parser/recursion effects remain visible.

Final selected schedules overlap the full target and each other; they are not a disjoint goal partition. Complete means successful exit, no timeout, nonempty real JSON, exact announced cardinality, unique goal/behavior plus function/property identities, strict Valid/passed agreement and all seven literal property columns preserved. Empty or failed/timeout exports remain diagnostics. Some finite harnesses declare a local flexible-array record; WP reports undefined uint8[] array size. This model failure is not a successful early-path proof. Other packed byte-buffer casts and signed/unsigned-char pointer warnings remain explicit Typed/provenance boundaries. Inactive behavior posts are vacuous, not reached behavior guarantees. From results must be interpreted with the corresponding target exit and helper preconditions.

Ordinary callers are actual `dnsSdResponderParseNsRecords` and `dnsSdResponderParseAnRecord`. Their independent full/call-requirement attempts retain scan, name comparison, service ownership and callback/state assumptions. NULL responder-context fixtures return before the TXT target and are unused-input observations only. The native fixture also reaches actual ParseAnRecord for three binary payloads and checks both matching service conflicts and surrounding byte frames. This does not establish ordinary caller closure.

The same immutable native fixture is compiled with original and candidate views, plain and ASan/UBSan, using real project/helper/libc bodies and no wrappers or excluded network providers. Sparse native bytes are poison-initialized, unlike sparse Eva uninitialized storage. Two same-pointer/overlap layouts are captured compiler/ABI/effective-type observations, not portable alias/provenance theorems. Invalid-memory/lifetime controls are not claims of ordinary network reachability. Native mode13 can legitimately yield only the fixture fallback abort if the actual memcmp stops before the inaccessible tail; only a raw sanitizer diagnosis supports a memory rejection. Actual widths, categories, source lines and allocation geometry must come from the completed raw logs. Actual `-M` before/after inputs cover consumed headers, not an exhaustive SDK or runtime library build identity.

The first candidate03 materialization generated the intended source but its regex-based delta checker also prefixed `service->metadataLen` inside a min expression while reconstructing expected text. That preparation failed before analysis. The failed producer is preserved, and a separate captured literal-pair audit validated every existing generated view without rewriting it. Earlier unexecuted native-plan syntax failure and all source/tool versions are retained; no historical capture is reconstructed.

The current shared authority is annotated project C/H plus the existing contract-interface machinery. The worker emits immutable candidate revisions and affected consumer publication requests, and checks exact effective declaration/definition imports with two constructed callers. Actual predecessor-stale and dropped specifications are rejected. There is no central catalog/status publication adapter in this private harness, so private copies are not presented as shared publication. Root publication/invalidation and acceptance remain separate. Reviewed, accepted and certified are false.

The full preflight uses `-print-libc` and exports the modeled memcmp declaration. Final normalized `-print` outputs omit that standard-library declaration. The validator records this absence instead of asserting an exact final normalized match; it retains the actual preflight contract, all local model and installed-share hashes, resolved executable hashes, and the final named memcmp call requirements. Seven project-function declaration/definition interfaces including the target are compared wherever exported. This is specification provenance, not a proof of libc semantics.

The imported bodyless memcmp specification also has indirect-only compared-byte From, exported as Considered valid, while the actual From output reports direct byte dependencies for the call. These are retained as an explicit external-model assumption/analysis boundary, not a separately validated libc body contract. Final context records include the library rows. The target’s finite Valid From results do not close this external dependency.

Metadata is a declared 128-byte array member. Native positive cases skip a compared min-prefix above128 while retaining huge unused advertised lengths. No portable subobject-bound or effective-type/provenance guarantee is inferred from enclosing-allocation byte validity alone. That domain/model boundary remains open; no blanket unused-length restriction or third refinement was introduced. The independently open class_less/class_greater functional posts are reported separately from the data posts involving memcmp; not every solver failure is attributed to the same model limitation.

The final fixed sequence is now closed: independent54 commands (11 nonempty WP,2 empty exports,10 wall timeouts,2 model failures,29 Eva), fresh combined15 (10 nonempty exports,5 flexible-array model failures), and native156. Each formal phase captured9505 inputs and all751 share files unchanged; native captured9661 unchanged. Full target207, original44 and scoped caller60/61 schedules timed out without JSON. Selected posts2/7, frames154/154, call requirements0/12 and RTE17/30 overlap and are not a synthetic complete inventory. Type_less/type_greater posts are proved; class_less/class_greater and the three data posts remain open. Original caller full results19/44 and18/45, scoped requirements0/16 and5/16 retain their separate source scopes. Empty original caller requirement schedules prove nothing. The actual endian helper is2/2; its false post remains open at2/3. Combined seven byte-buffer contexts remain138/140 (readonly139/140), swap4/4; NULL-context callers233/244 return before the TXT target. Every combined schedule has zero exported RTE; this is not universal runtime safety.

All four native positive runs observed MATRIX15096 READONLY2 UNUSED4 ABI_ALIASES2 CALLERS3 CALLER_UNUSED2, with record10/rclass2/rdata10/service248/metadata88/metadataLen216/size_t8. The28 controls all aborted:18 sanitizer memory diagnoses and10 false-oracle assertions. In each source variant, NULL record/service controls1/3/12 are UBSan member-access diagnostics without inferred load width. Control2 is READ2 at offset2 of a1-byte allocation; control4 READ8 at216 of217 bytes; control5 memcmp requests1 byte at payload offset10 of10 bytes. Controls6/7 are use-after-free READ2 at2 of10 and READ8 at216 of248. Control13 is an ASan interceptor heap-buffer-overflow: reported READ248 at the first poisoned address offset248 of allocation248. The source memcmp argument starts at metadata offset88 and requests248 bytes, ending336, so its extent exceeds that allocation by88. The diagnostic bad address is not the original argument pointer and the report is not evidence of a machine load of248 bytes starting there. Separate declared metadata128-member bounds/effective-type issues remain qualified. The reader binds exact per-view target source lines and raw categories; no execution is a portable lifetime/alias or network-reachability theorem.

The final execution planner source02 was invoked before its required decision record existed; its guard failed before any analyzer/native invocation, and its dependent outer launch created only an empty directory before failing the missing-map read. After the decision capture closed successfully, byte-identical substantive drivers in source03 ran the fixed sequence once. Preparation/source02 and empty launch01 remain preserved. Final draft04's unexecuted generic geometry reader would have interpreted every ASan address as an access start; draft05 explicitly separates interceptor diagnostic addresses from source argument extents before the first reader invocation. This is postprocessing preparation only, with exact lineage and no analysis/native rerun.

The first read-only publication attempt stopped during expectation generation: its orchestration supplied nonexistent native03-headers, whereas every actual formal/native command correctly used native03-check. The captured reader failed before publishing expectations, and no subsequent validation/test/seal step ran. Its stable before/after inputs, failed argv/log and source01 map are retained. The corrected publication map derives this path from the completed execution map and checks all supplied input paths before launch. The reader semantics, actual source/headers, proof/native commands and results are unchanged. This is a metadata-path correction, not a reconstruction of historical capture or an analysis/native rerun.


Use a fresh checkout matching the captured C/H and a fresh local baseline for `dnsSdResponderCompareTxtRecord`, with the enabled measured DNS-SD/mDNS profile. Supply explicit absolute paths for the baseline, bundled candidate03 assets/views, tools03 and final replay source. All drivers derive the project root from cwd. Never replay a historical baseline command's absolute paths into another tree.

1. Run `materialize.py --assets ASSETS --expected-views BUNDLED_VIEWS --out FRESH_VIEWS`. It checks current source equality and regenerates all source/header annotations with unchanged executable tokens.
2. Use the fresh `MATERIALIZED.json` emitted by step1 via `--materialization`. Run the separately bundled `setup_portable.py` sequentially with `--phase discover`, `headers`, `preflight`, fresh `--out`, and the preceding `--headers` paths. Every invocation accepts `--tools --baseline --assets --views` and can emit its exact plan before execution.
3. Run `reuse_materialize.py --assets ASSETS --views FRESH_VIEWS --stale-contract stale-target-contract.txt --out FRESH_REUSE`; then `reuse_portable.py` with explicit `--tools --baseline --reuse --preflight --headers --phase discover/check`, adding `--discovery` for check. The current target/helper header imports must match actual merged definitions; predecessor and dropped imports must fail the equality check. These are zero-goal checks, not proofs.
4. Copy the exact bundled native fixture alongside the same candidate assets. Run the native readiness `setup.py` from native-source04 with explicit `--tools --baseline --assets NATIVE_ASSETS --views --old-headers --phase discover/check --out`, adding `--discovery` for check. This binds the actual fixture and consumed headers before any build/runtime execution.
5. Run final-source03 `replay.py` with `--tools --baseline --assets --native-assets --views --headers --native-headers --preflight --consumption --decision --out --phase independent`, followed by a fresh `combined` invocation after closure. Fixed wall90s, prover1s, par1; no saved states or inline options. The decision record and all consumed contracts are immutable inputs.
6. Run final-source03 `native.py` with explicit `--tools --baseline --assets NATIVE_ASSETS --views --headers NATIVE_HEADERS --preflight --formal INDEPENDENT --combined COMBINED --consumption --decision --out`. It requires completed stable captures and performs the exact 156-command build/header/positive/control plan; no provider substitution.
7. Use `validate.py` with explicit source/profile/phase paths and `--expected` frozen expectations. The read-only validator regenerates argv, checks current captures and source/config/contract/header identities, preserves all seven property fields and duplicate multiplicity, and allows real solver/export variance. It never replaces fresh output with worker results. `--driver-dir` and `--native-driver` point at final-source03; `--check-wp` is the pinned LEANin checker. Historical audit/seal commands are separate from this fresh-output validator.

Exact actual worker argv are preserved in each phase's `plan.json`, `executed.json` and per-stage `argv.json`; final execution and publication maps pin their entrypoints. Initial/refinement outputs, failed setup metadata and finite native results are separate source-bound records. A coordinator replay must generate its own headers and consumption outputs at the paths actually used; equal source bytes do not establish retrospective capture.

