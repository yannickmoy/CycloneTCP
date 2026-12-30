# Repaired MLD StateChangeEvent / Unsolicited investigation

Local unreviewed submission; reviewed/accepted/certified=false. No production executable/model changes. No general API closure.

Scope: all eight groups inactive; readonly/partial context, unused NULL/typed-alias group address. State requires initialized copied interface and non-EXCLUDE zero-count filter. Fresh Find and original helper/caller cuts remain separate. One actual-body inlining diagnostic has the same target domain with explicit consumed helper-clause omissions.

Schedules:
- primary/ipv6CompareSrcAddrLists: 41/41,RTE15/15
- primary/ipv6FindSrcAddr: 29/33,RTE10/10
- primary/ipv6UpdateMulticastFilter: incomplete/missing export;announced[559]
- primary/mldNodeFindGroup: 52/52,RTE13/13
- primary/mldNodeSendUnsolicitedReport: 26/27,RTE5/6
- primary/mldNodeStateChangeEvent: incomplete/missing export;announced[1188]
- primary/ndpUpdateAddrList: incomplete/missing export;announced[135]
- evidence/combined-proofEventPartial: 285/285,RTE0/0
- evidence/combined-proofUnsolicitedPartial: 6/6,RTE0/0
- evidence/false-mldNodeFindGroup: 1/2,RTE0/0
- evidence/false-mldNodeSendUnsolicitedReport: 3/4,RTE0/0
- evidence/false-mldNodeStateChangeEvent: 259/260,RTE0/0
- evidence/false-separation-wp: 5/6,RTE0/0
- evidence/modular-proofEventAlias: 13/13,RTE2/2
- evidence/modular-proofEventPartial: 11/11,RTE0/0
- evidence/modular-proofEventReadonly: 5/10,RTE0/0
- evidence/modular-proofFindInactive: 6/6,RTE0/0
- evidence/modular-proofUnsolicitedAlias: 6/6,RTE1/1
- evidence/modular-proofUnsolicitedPartial: 6/6,RTE0/0
- evidence/modular-proofUnsolicitedReadonly: 3/5,RTE0/0
- inline/combined-proofEventPartial: 574/574,RTE0/0
- inline/combined-proofUnsolicitedPartial: 16/16,RTE0/0
- inline/false-mldNodeSendUnsolicitedReport: 7/8,RTE0/0
- inline/false-mldNodeStateChangeEvent: 519/520,RTE0/0
- inline/false-separation-wp: 5/6,RTE0/0
- inline/independent-mldNodeSendUnsolicitedReport: 93/93,RTE29/29
- inline/independent-mldNodeStateChangeEvent: incomplete/missing export;announced[1226]

Controls:21effectiveEva;7effective namedfalseWP;2ineffective records.

Limitations:
- Both primary candidates require a readable containing context and only eight initialized NON_LISTENER states. The context may be readonly, other fields and padding need not be initialized, and groupAddr may be NULL or an unused typed-member alias. State additionally reads context.interface before lookup, so its pointer value must be initialized, without requiring the pointee. Non-EXCLUDE mode plus readable initialized newFilter.numSources==0 avoids creation; source-address bytes are unused. No writability or separation condition is imposed. Field-address formation and Typed alias/validity hypotheses remain distinct from payload initialization.
- All active rows are excluded, including legitimate no-match and matching non-INIT/unchanged-filter calls. EXCLUDE or positive-count creation paths, state/filter changes, timers/RNG and sends remain outside the theorem. A legitimate EXCLUDE call can ignore newFilter entirely if actual Create rejects a valid nonmulticast address; this narrower contract does not cover that original case. Native reached-Create uses an abort-only boundary and does not establish the excluded helper return/effects. No whole API or public caller closure.
- Fresh inactive-only FindGroup replaces its fallback, with one bounded loop and a NULL-result/From claim. Its independent52/52 source-bound schedule is separate from target obligations; no historical lookup result or initialized-return bridge is imported. Original IPv6FindSrcAddr retains four memcmp byte/validity cuts; Compare success under its declared helper requirements does not close those cuts or assert functional set equality. Other original helper/caller contracts and loops are unchanged.
- Initial modular targets and one distinct actual-Find inlining diagnostic retain exact target requirements/posts/frames, profile and limits. Five explicit helper-contract blocks are removed in the private inline view:two actual C views and three matching private providers. The inline commands consume the C views and already-bare private Find header; the provider files are preserved for declaration consistency but are not parsed in this follow-up. The three pre-RTE parsed views each contain only the actual inlined loop annotation inside each target body, no assumed statement contract. The original Find body is expanded before RTE/Eva/WP. Generated RTE/assertion cuts still require their own proofs. No separate native inline run, no solver-goal union and no assumption from omitted helper contracts.
- Initial State scheduled1188goals then timed out without JSON; initial Unsolicited26/27 retains the returned-pointer initialization goal. The distinct inline outcomes and all saved-context results appear verbatim below. Missing/zero/incomplete exports are not proof, and completed finite callers or selected posts do not close unresolved producer/callee/RTE/loop/model cuts. Independent, modular, actual-body Eva/From and combined scopes stay separate. Readonly static initializer-model gaps are not repaired by native success.
- Private C definitions and exact private provider declarations carry three contracts; corresponding private header fallback contracts are removed to avoid incomplete context types. Original public headers remain unchanged. Candidate patches are against the repaired captured baseline; executable tokens/features/models unchanged. This is not a generally installed public specification. Native-only unchanged IPv6 C/H preserve actual global constant binding.
- Actual ordinary ipv6UpdateMulticastFilter and ndpUpdateAddrList are independently selected under original contracts as diagnostics; their missing exports do not certify downstream calls. Finite constructed ordinary challenges reject the stronger target domain and are not executions of those complete public callers. Unsupported or bodyless broader clock/send/helper boundaries remain open; RNG scope is functional only, with no crypto/security analysis.
- Per native view20 restricted primary calls(16initialized full byte frames,2partial,2readonly),153broader primary calls(32Unsolicited first-match cases,121Event unchanged-filter cases),14direct helper-mode calls plus one explicit Compare check in the Event duplicate case(15explicit positive helper invocations total). The frozen native plan/HELPERS line counts only the14helper-mode calls; internal helper invocations are not a measured total.40total abort controls include12direct excluded services and4actual reached prefixes per view, plus3returned false-post aborts and self-separation. Five selected actual definitions/four prefixes are selection/linkage rather than universal coverage. No successful backend/provider or observer substitution; real libc memcmp used.
- Native first-match cases include28later duplicate INIT entries after an earlier non-INIT match, so no send must occur;16typed group aliases are checked. The Event matrix spans three recognized states,two filter modes,source counts0..4,first/last slots and same-object filter aliases. Addresses and duplicate-bearing lists are deliberately constructed, with arbitrary nonmulticast stored group addresses; these are finite implementation observations outside the primary domain and protocol/public-caller claims. Partial objects are not byte-compared; full frames have initialized bytes. UBSan/GCC capture is not a universal effective-type/provenance/padding theorem.
- Dedicated pending finding MLD-SOURCE-LIST-DUPLICATES records actual TRUE for[A,A] versus[A,B] and the constructed Event retaining its old filter. Current written memory/initialization/capacity preconditions do not state uniqueness, while ordinary list-building representation/caller uniqueness remains unassessed. The formal Compare schedule has no functional set-equivalence post. No production fix, network reachability or memory-safety claim; intended representation must be reviewed before a serialized repair.
- Controls are source/alarm/own-return bound. Stronger-domain rejections are not automatically original memory defects. Unknown earlier cuts, empty or pruned target exits and model-translation failures cannot make an intended control effective. Native aborts and named WP false goals remain separate from Eva evidence; actual output/statuses and every seven-column CSV row/continuation/multiplicity are retained.
- Profile freshly measured: dual-stack MLD,noRTOS/defaultmalloc,8groups/4sources/8cache,actual EthernetVLAN/VMAN/porttagging and IPv6stats/PMTU/fragment/NDP branches enabled; ICMPv6stats/MEMtrace disabled,MLDtrace undefined. Native positives do not execute clock/RNG bodies; those services are explicit abort-only exclusions. Typed unsupported alignment/function-pointer checks and union/model warnings remain explicit; no Bytes acceptance or initialization bridge.
- All751installed share files,27856nativeSDK headers,source/siblings/config/resolvedtools/actual commands are captured, not a fullOS/shared-library/plugin image. Postprocessing captures actual closed raw output trees contemporaneously. Raw CSV/status hashes preserved; narrow generated-builtin-directory normalization leaves other fields/multiplicities intact and genuine solver/status variance separate. All historical predecessor sealed bytes remain unchanged.

Candidate1 source/profile/positive/false C-definition and private-provider parses succeeded36stages. Candidate2 copies all candidate1 assets exactly, adds finite fixtures and two unchanged IPv6 native-only source/header files for actual constant binding. Fixture31zero-goal/strict checks passed. Unexecuted draft cleanup/driver-copy diffs preserved; no analysis retry.

Policy31+feature15 passed under contemporaneous capture.
From CycloneTCP run candidate1/replay.py --run FRESH_BASELINE --out FRESH_PRIMARY, candidate2/evidence.py and candidate2/native_replay.py with the same arguments in their own fresh roots; inline1/inline_followup.py is a distinct fourth phase; inline1/inline_setup.py provides three fresh diagnostic parsed bodies for the portable reader. Wrap each with full_share_freeze.py and exact generatedconfig/Why3/native/WP/runner pins. Portable read-only replay_validator.py accepts explicit --run --primary --evidence --native --inline --inline-setup --out and optional --expect. Complete consumed asset trees and successful nonempty schedules require exact2/4field identities. Genuine verdict/status/missing-report and conditional-stage variance is recorded separately.
