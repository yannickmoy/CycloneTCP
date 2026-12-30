# Repaired IPv6 MTU setter/getter investigation

Local unreviewed evidence; reviewed/accepted/certified=false. No production/model change.

Schedules:
- primary/ipv6GetMtu: 29/29, RTE 9/9
- primary/ipv6SetMtu: 46/47, RTE 13/14
- primary/netLock: 5/5, RTE 1/1
- primary/netUnlock: 5/5, RTE 1/1
- primary/nicGetPhysicalInterface: 35/36, RTE 16/17
- primary/osAcquireMutex: 1/1, RTE 0/0
- primary/osReleaseMutex: 1/1, RTE 0/0
- evidence/combined-proofActive-ipv6SetMtu: 18/18, RTE 0/0
- evidence/combined-proofCycle-nicGetPhysicalInterface: 9/9, RTE 0/0
- evidence/combined-proofSelf-ipv6GetMtu: 10/10, RTE 0/0
- evidence/false-ipv6GetMtu: 0/1, RTE 0/0
- evidence/false-ipv6SetMtu: 0/1, RTE 0/0
- evidence/false-nicGetPhysicalInterface: 0/1, RTE 0/0
- evidence/false-separation-wp: 9/10, RTE 1/1
- evidence/modular-proofActive: 16/16, RTE 0/0
- evidence/modular-proofChain: 16/16, RTE 0/0
- evidence/modular-proofCycle: 4/4, RTE 0/0
- evidence/modular-proofLow: 10/10, RTE 0/0
- evidence/modular-proofNull: 21/22, RTE 0/0
- evidence/modular-proofReadonly: 9/9, RTE 0/0
- evidence/modular-proofSelf: 10/10, RTE 1/1
- inline/combined-proofActive-ipv6SetMtu: 32/32, RTE 0/0
- inline/false-ipv6SetMtu: 0/1, RTE 0/0
- inline/independent-ipv6SetMtu: 94/94, RTE 36/36

Controls: 7 effective Eva, 5 named false WP, 9 ineffective records.

Scope/limitations:
- Initial independent Getter29/29 is for the explicit candidate domain, including NULL/readonly/partial input and exact linkMtu self-output. Output must be separated only from netContext field, which excludes some concrete aliases whose overwritten pointer would happen to remain valid. No whole-interface writability/initialization or blanket interface-output separation is assumed.
- Setter handles the full size_t MTU range and NULL before any read. Every nonNULL call locks then executes the actual bounded physical-interface walk, even below1280. Only >=1280 reads the terminal driver/MTU; only accepted values require writable logical linkMtu. Readonly/uninitialized linkMtu on errors and unused parent/driver at zero count are retained. The returned status predicate uses prestate selection; no claim that an overlapping driver remains unchanged after a successful field write.
- Fresh NIC helper domain follows only reached parents up to cached root numInterfaces, permits cycles and root outside the interfaces table, and may return an unread final parent at count exhaustion. There is no executable interfaces-table read. Structural inductive imReached and a well-founded integer-recursive imPhysical are definitions, with no user axioms or successful/init bridge. Validity/initialization requirements stay separate and guarded. Function/loop/assertion/termination obligations are independently selected; the initial pointer-value RTE remains an open helper cut.
- Initial modular Setter46/47 retains a returned-local initialization goal; helper35/36 is not accepted as a general provider. The separately recorded actual-NIC-body inline diagnostic omits only its private declaration/definition contract, retains all actual loop/ghost annotations, and audits the transformed target for no residual callee call or assumed statement contract. Target requirements/posts/frames and executable tokens/profile are unchanged. Inline schedules never replace or aggregate initial modular results. No result initialization assertion or installed model change.
- Original netLock/netUnlock C/H contracts and real noRTOS bodies are freshly checked (5/5 each); fresh actual osAcquire/Release contracts each1/1. Their readonly NetContext contract still requires readable containing storage, although mutex payload is unused in noRTOS. No RTOS/other-profile claim.
- Native original/candidate each292 direct target calls (280 matrix,7 partial/readonly/self/cycle cases,5 NULL), plus3 direct physical helpers and4 false/separation aborts. Matrix is seven size_t values by five driver maxima by four graphs with real getter after setter. One UINT_MAX graph exits immediately on its root driver; cycles exercised only with small finite bounds. Counts are finite GCC/x86_64/UBSan observations, not exhaustive graph/range proof or portable padding/provenance/effective-type theorem.
- Native uses seven verbatim selected preprocessed definitions/four once-retained declaration/global prefixes, real locks and libc; no hardware callback, logger, allocator or successful substitute provider. Selection count is linkage rather than universal execution coverage. Full aggregate frame comparisons use initialized ABI storage; partial/readonly cases avoid uninitialized payload reads. Native matches initial candidate only; inline annotations receive token/parsed-source audit and no new native coverage claim.
- No internal production callers of the two MTU APIs were found in captured C/H source; proof entries and native set→get sequences are constructed public API contexts, not an ordinary application proof. Independent/helper/modular caller WP, actual-body Eva/From and loaded saved contexts remain separate. From rows retain Valid/Considered valid/Unknown status and do not replace frame/post proof.
- All proof exports require successful exit, nonempty JSON, announced count, unique(goal,behavior) and full4field identity, strict boolean iff Valid. Missing reports/zero schedules/timeouts/model failures remain diagnostic. Controls require named source-bound first alarms and reached own returns for false posts; Unknown or earlier-cut outcomes remain ineffective. Early false witnesses do not establish consistency of the entire active typed domain.
- Private target/NIC contracts are matched through late providers after complete types; public contracts are not installed. NIC original public contract is removed only in private header. Original noRTOS header may be consumed via relative include while private C-definition contract merges; exact dependencies/parsed definitions preserved. Original NIC table/whole-object assertions were explicitly replaced or removed, and every new obligation remains accountable.
- Typed memory initialization/union/alignment/Hoare and unsupported function-pointer guard qualifications remain visible. Enabled IPv6/NDP/virtual/VLAN/porttag/noRTOS profile, MTU1280, size_t64/uint32; no feature/model change. Full751 installed-share files and27856 nativeSDK headers plus source/siblings/config/resolvedtools/actualargv frozen; not entire OS/shared libraries/plugin image.
- Preparation failures preserved: native1 lacked limits.h for UINT_MAX and failed strict syntax; native2 adds only that include. Initial orchestration self-review incorrectly required exactly one identical mutex contract string per file and stopped before any substantive invocation; corrected runner2 retains the failure and binds exact adjacent contracts in final reader/audit. No solver rerun from these tooling corrections.
- No confirmed production defect or source fix. Prior2219-file RemoveRouter/Flush seal remains unchanged. Review/acceptance/certification false; no general API certification.

Policy31+feature15 passed under contemporaneous capture.
From CycloneTCP fresh baseline.py then candidate1/replay.py and evidence.py, native2/native_replay.py, inline1/followup.py --run BASE --out freshOUT under full_share_freeze.py. Read-only replay_validator.py takes explicit --run --primary --evidence --native --inline --out and optional --expect. Exact fresh source/config/argv required; solver/property variance reported separately.
