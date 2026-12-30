# Repaired IPv6 HopLimit setter investigation

Local unreviewed evidence; reviewed/accepted/certified=false. No production/model change.

Schedules:
- primary/ipv6SetDefaultHopLimit: 32/32, RTE 8/8
- primary/netLock: 5/5, RTE 1/1
- primary/netUnlock: 5/5, RTE 1/1
- primary/osAcquireMutex: 1/1, RTE 0/0
- primary/osReleaseMutex: 1/1, RTE 0/0
- evidence/combined-proofActive-ipv6SetDefaultHopLimit: 12/12, RTE 0/0
- evidence/false-ipv6SetDefaultHopLimit: 0/1, RTE 0/0
- evidence/modular-proofActive: 7/7, RTE 0/0
- evidence/modular-proofNull: 11/11, RTE 0/0
- evidence/modular-proofReadonly: 7/7, RTE 0/0
- evidence/modular-proofZero: 7/7, RTE 0/0

Controls: 4 effective Eva, 1 named false WP, 0 ineffective records.

Scope/limitations:
- Candidate covers the entire uint8_t input range. NULL interface or zero hopLimit returns invalid before any storage access. Active calls require readable containing interface, initialized netContext pointer, readable containing NetContext for the original noRTOS lock contract, and writable defaultHopLimit/curHopLimit fields. Neither target field requires an initial value; no whole-interface initialization/writability or separation assumption.
- Actual source writes defaultHopLimit before curHopLimit, then rereads the unchanged netContext field for unlock. Only the two actual distinct byte fields are in the active frame. Exact return, final values, field initialization, termination/noexit and explicit From clauses are separate proof obligations. No implicit whole-object/padding initialization theorem.
- Original netLock/netUnlock C/H contracts and real noRTOS bodies are freshly independently selected, with fresh actual osAcquire/Release frame/termination contracts. No RTOS/mutual-exclusion theorem or inherited prior success. Original noRTOS header may be consumed through Common/os_port.h while private C-definition contract merges; native dependencies and parsed merged clauses record this distinction.
- No internal production callers of ipv6SetDefaultHopLimit were found in captured C/H. Modular and actual-body entries are constructed public API contexts. Loaded saved-context WP is a separate finite result. Literal From statuses (Valid/Considered valid/Unknown/Dead) and property multiplicities are retained; they are not added to independent post/frame closure.
- Native original/candidate each261 direct target calls: all256 uint8 values on one initialized interface, four NULL/zero/readonly/partial quiet calls, and one partial active call. The full value matrix is finite captured-GCC/x86_64/UBSan evidence for those objects, not exhaustive storage, alias, concurrency or API proof. Four false-post aborts total cover early and active return witnesses; formal false WP/Eva efficacy is independently classified.
- Native uses five verbatim selected preprocessed definitions/three once-retained declaration/global prefixes and real locks/libc. No fake successful provider, excluded backend, wrapper or observer. Selection/linkage count is not universal execution. Matrix byte-frame checks use actual memcpy copies of initialized storage, not a portable padding/provenance theorem. No external data pointer creates a meaningful caller separation obligation; none is fabricated.
- Enabled IPv6/NDP/noRTOS, trace0, exact uint8_t width/range are checked in both source views. No feature or installed-model modification. Target C contract matches a late private declaration after complete types; public header remains byte-identical and no contract is installed. Other feature layouts/RTOS implementations are outside the theorem.
- Every completed WP report requires successful exit, nonempty JSON, announced goal count, unique(goal,behavior) and full4field identity, boolean passed iff Valid. Missing reports, model warnings and timeout outcomes are diagnostic. Named negative controls require first source-bound alarms; false Eva posts additionally require nonbottom own target returns. Earlier cuts/Unknown/pruning are ineffective. Native observations do not transfer formal control efficacy.
- Typed model/union/alignment/unsupported function-pointer guard hypotheses remain visible. Full751 installed-share files and27856 nativeSDK headers plus snapshot/siblings/config/resolvedtools/actualargv are captured, not the entire OS/shared-library/plugin image. Seven-column CSV and continuations roundtrip exactly, duplicates retained; only observed generated builtin directories normalize, and genuine solver/status variance is separate.
- No confirmed production bug or executable repair in this task. Prior1261-file MTU seal remains unchanged. This is a local unreviewed candidate; reviewed/accepted/certified=false. Independent, helper, caller, combined, From and finite native results are never summed into a general API certificate.

Policy31+feature15 passed under contemporaneous capture.
From CycloneTCP fresh baseline.py then candidate1/replay.py and evidence.py, native1/native_replay.py --run BASE --out freshOUT under full_share_freeze.py. Read-only replay_validator.py takes explicit --run --primary --evidence --native --out and optional --expect. Exact fresh source/config/argv required; solver/property variance reported separately.
