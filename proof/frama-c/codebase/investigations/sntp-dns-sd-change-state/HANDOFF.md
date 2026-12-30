# DNS-SD ChangeState handoff

General callback investigation remains unresolved; reviewed/accepted/certified are false.

Final independent target: 40/55, RTE 14/26. Selected no_callback: 21/22, zero exported RTE; initialized timestamp remains open. Actual Tick: 90 seconds/no JSON. Each of three finite Eva→WP schedules exported19/19 and zero RTE; callback-inactive behavior clauses do not imply callback output preservation. Helpers/controls are separate in result.json.

Native: four35-case original/candidate plain/sanitized runs,26 effective sanitizer/assertion/exclusion controls,98 exact commands,20 before/after actual-M sets. Actual callback mutations, cached-context/re-read lock routing, readonly unused context storage, target-only service-free and actual Tick tie-break behavior observed. Callback-free context UAF and NULL lock contexts expose unresolved dynamic lifetime/call requirements. They need not violate this candidate's entry clauses; no enforced candidate exclusion or confirmed production bug is claimed.

Four explicit sidecars are selectively imported into original bodies with exact effective-interface checks; other interfaces/body annotations and original libc origins remain intact. Private no-RTOS helper contracts are independently tested but not centrally accepted. Actual core/socket.c closes the missing SOCKET_DEFAULT_MSG definition in final02; formal01 failures/interrupt and all full-catalog setup failures remain preserved. One source-closure refinement, no requirement/body/model changes. No combined best-of count.

Full scope: /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/runners/packages/dns-sd-lifecycle/change-state-v1/FINAL_SCOPE02.md
Reports and replay maps: /home/moy/framac-proof-evidence/dns-sd-lifecycle-20261230/change-state
Source runner: /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/runners/packages/dns-sd-lifecycle/change-state-v1
Contracts: /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/contracts/packages/dns-sd-lifecycle/change-state-v1
Result SHA256: 5a5df907b76056232c54a5dea3506c06bcd046119f0925b873820bd0aa236865
Assets: 41; raw files: 23184. Captured31 policy and15 feature tests pass.

Replay: materialize using selective_prepare.py with a fresh compatible baseline/private snapshot and explicit paths, then replay_formal02.py --consumption ... --why3 ... --out ...; replay_native.py accepts explicit original/candidate roots, native profile, header manifest and output. validate.py accepts a fresh formal output and explicit closed capture paths. See recorded command maps for exact profiles, headers and source closure; no old saved state is reused.

Next source-only preparations: dnsSdResponderSendProbe, then dnsSdResponderSendAnnouncement. No new analysis started before this seal.
