# DNS-SD SendProbe handoff

General functional/memory investigation remains unresolved; reviewed/accepted/certified=false. Candidate requires only unconditional service/context/interface prefix readability/initialization and proposes a return set. It does not impose whole strings, full-object initialization, allocator success, or unused-storage requirements to close early allocation errors. Allocation-success string/capacity/ownership and helper/caller obligations remain open. No bounded frame or termination theorem.

| Schedule | Passed/total | RTE passed/total | Completed nonempty export |
|---|---:|---:|---|
| wp-encoders | None/None | None/None | False |
| wp-alloc-chain | 21/29 | 15/23 | True |
| wp-net-buffer | None/None | None/None | False |
| wp-create-delete | None/None | None/None | False |
| wp-formatters | None/None | None/None | False |
| wp-send | None/None | None/None | False |
| wp-target | None/None | None/None | False |
| wp-actual-caller | None/None | None/None | False |
| wp-false-return | 2/8 | 0/0 | True |
| combined-ordinary | 2/2 | 0/0 | True |
| combined-invalidInstance | 2/2 | 0/0 | True |
| combined-nullInterface | 2/2 | 0/0 | True |

These scopes overlap and are never summed. Each combined2/2 contains ONLY vacuous terminates-false/exits-true clauses and zeroRTE: no additional WP safety/result proof. Separately, ordinary Eva has64Valid target rows and reaches NO_ERROR/OUT_OF_RESOURCES; invalidInstance has49Valid/15Dead. NullInterface has26Valid/38Dead with earlier uninitialized-name pruning, so it does not formally cover the native initialized-name NULLinterface fault. Missing/failed/empty reports and console-only goals remain diagnostic. Full goal identities, seven-field literal property rows, duplicates, warnings, From rows and control reachability are in validation01/result.json.

Final native02: four50-case original/candidate plain/sanitized programs, each36valid packets/14actual error cases/72records;20negative controls and two real32MiB resource children. Exact retained counts are in native-audit02. Actual packet order/question/SRV/TXT/header-counter conversion/cleanup and ignored UDP failures observed; no network-delivery claim. Six exact-typed real delegates; sole IP transmission exclusion aborts, with direct and reached controls. Actual ordinary Tick remains a formal caller attempt, not a native caller result. NULLinterface can satisfy the prefix-only candidate but faults later at actual SRV; other prefix/lifetime controls retain their exact invalid-memory scope. No arbitrary alias/lifetime theorem.

Native01 is preserved separately with narrower compiler-auxiliary coverage. Native02 keeps identical bodies/fixture/oracles and captures the entire selected GCC installation plus explicit external startfile/ELF files. Runtime/SDK scope is recorded, not retroactively applied to old phases. Original/candidate native preprocessing matches after only private root spelling normalization; strict warning exceptions are exactly three original sign-compare objects.

Selective original-body Importer uses one target sidecar, retains all helper C/H/body/library annotations, and matches759 effective interfaces/21actual units before analysis. Canonical source/template/site audit later confirms the captured interfaces; its retrospective chronology is explicit. No historical helper proof or repaired-formatter native result is reused as formal acceptance. Repaired source aggregate is9cd13d3b05d34504ab5f3eb811453ac27e7028798cc2b5497ae69605b979e1ae.

Evidence: /home/moy/framac-proof-evidence/dns-sd-lifecycle-20261230/send-probe
Source packages: /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/runners/packages/dns-sd-lifecycle/send-probe-v1, /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/runners/packages/dns-sd-lifecycle/send-probe-native-v1, /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/runners/packages/dns-sd-lifecycle/send-probe-audit-v1, /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/contracts/packages/dns-sd-lifecycle/send-probe-v1
Result SHA256: 6693b9696b12a619b2a61c966e6a184a09ed41ec1fe2a3e2e78612ab70c42556
Assets 28; raw files 65149. Captured31 policy/15feature tests pass.

Replay accepts explicit snapshot root/baseline/contract/consumption/Why3/native profile/header/phase output paths through prepare03.py, replay_formal.py, replay_native.py and the read-only validators. Use fresh outputs and full captures; no saved states or historical solver rows are substituted. Review exact FORMAL_MAP03/NATIVE_MAP02 and preparation maps, source/template hashes and consumed-header inventory.

Next source-only preparations: reserved SendAnnouncement, then eligible SendGoodbye subject to fresh deduplication. No successor analysis is included in this package.
