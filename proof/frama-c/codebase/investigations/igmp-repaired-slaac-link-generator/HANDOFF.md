# SLAAC LinkChange / GenerateLinkLocal — local unreviewed handoff

Reviewed, accepted and certified are false. Original-body ACSL Importer, actual noRTOS, enabled IPv6/SLAAC/VLAN/port-tagging, trace0,3 address slots/2DNS slots, Typed/local string model.

Link covers NULL, stopped partial/read-only context, running manual-DNS link-down and running link-up retaining a permanent address. Generator covers readable partial contexts with an active permanent first address. Every nonNULL Link context additionally requires the copied interface pointer to be NULL or an object pointer; stopped inputs still require no interface dereference. Both link-up/generator scopes explicitly require the logical-interface table count0; actual helper still executes before permanent-state inspection. Arbitrary callbacks, automatic DNS clearing, nonzero-table general walks and address replacement remain outside the primary theorem.

| Final schedule | Valid / scheduled | Classification |
|---|---:|---|
| context-nicGetLogicalInterface | 8/8 | completed_nonempty |
| independent-nicGetLogicalInterface | 52/52 | completed_nonempty |
| context-ipv6GenerateLinkLocalAddr | 1/1 | completed_nonempty |
| independent-ipv6GenerateLinkLocalAddr | 29/29 | completed_nonempty |
| context-slaacGenerateLinkLocalAddr | 12/12 | completed_nonempty |
| independent-slaacGenerateLinkLocalAddr | 102/102 | completed_nonempty |
| context-slaacLinkChangeEvent | 19/19 | completed_nonempty |
| independent-slaacLinkChangeEvent | 157/157 | completed_nonempty |

All open formulas/keys, unsupported model guards, warnings,7-column CSV rows/multiplicity and From outcomes are in reader1/result.json. Independent, finite Eva→WP, modular fixture callers and original production callers are separate. Missing/empty exports never establish closure; valid properties downstream of an unproved cut are conditional.

Native original/candidate bodies:38 restricted primary calls,6 broader target calls,70 direct helper calls and8 abort controls per view. Broader cases include real user callbacks mutating the context net pointer, actual automatic DNS clearing, and nonzero logical-interface table walks. Actual replacement paths run the real formatter then reach abort-only ipv6SetAddr; no successful backend. Nine selected definitions/six original prefixes are selection/linkage counts, not universal execution. UBSan and frame checks are finite captured GCC/ABI observations.

Candidate2 corrected only a false-control initializer brace after strict rejection; the old parse/failure remain intact. All production bodies and original statement/loop annotations are preserved. One separate refinement added only the null-or-object-pointer guard for the unconditional cached interface copy. Initial156/157 Link includes that unresolved pointer-value cut and dependent partial statuses; it is not combined with the new theorem. No implementation repair or initialization bridge was applied.

Templates: /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/contracts/packages/router-advertisement-lifecycle/slaac-link-generator-v3. Replay: /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/runners/packages/router-advertisement-lifecycle/slaac-link-generator-v3/phase.py. Fresh read-only comparison: /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/runners/packages/router-advertisement-lifecycle/slaac-link-generator-report-v2/validate_replay.py. Actual production caller diagnostics: /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/runners/packages/router-advertisement-lifecycle/slaac-link-generator-ordinary-v1/phase.py. All current modes/native/tests/readers have independent source/share/SDK/runtime/ELF captures. Canonical publication and dependent invalidation remain root-owned.

Successors prepared: slaacInit and slaacStop, retaining their previous scope-review records; fresh lease/dedup precedes activation.
