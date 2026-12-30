# SLAAC Start / Deinit — local unreviewed handoff

Reviewed, accepted and certified are false. Original-body ACSL Importer; actual no-RTOS, IPv6/SLAAC enabled, address slots3, DNS slots2, trace0, Typed/local string model.

Start covers NULL and link-down/manual-DNS calls with no removable address. Active permanent addresses are allowed; inactive payload fields are unused. Automatic DNS clearing, link-up regeneration and removable/callback paths remain outside the candidate. Deinit admits NULL and partially initialized context fields, performs actual detach/unlock/memset, and keeps its original initialization assertions.

| Final schedule | Valid / scheduled | Classification |
|---|---:|---|
| context-osAcquireMutex | 0/0 | empty_not_certificate |
| independent-osAcquireMutex | 1/1 | completed_nonempty |
| context-osReleaseMutex | 0/0 | empty_not_certificate |
| independent-osReleaseMutex | 1/1 | completed_nonempty |
| context-netLock | 2/2 | completed_nonempty |
| independent-netLock | 5/5 | completed_nonempty |
| context-netUnlock | 2/2 | completed_nonempty |
| independent-netUnlock | 5/5 | completed_nonempty |
| context-ipv6FlushAddrList | 11/11 | completed_nonempty |
| independent-ipv6FlushAddrList | 34/34 | completed_nonempty |
| context-slaacStart | 13/13 | completed_nonempty |
| independent-slaacStart | 136/136 | completed_nonempty |
| context-slaacDeinit | 4/4 | completed_nonempty |
| independent-slaacDeinit | 38/46 | completed_nonempty |

Independent, finite Eva→WP, modular callers, From properties and controls are distinct. Missing/empty exports are never counted as closure. See reader1/result.json for exact four-field goal keys, all seven CSV fields and multiplicities, open goals and warnings.

Native original/candidate bodies:61 restricted primary calls,2 broader automatic-DNS calls,5 direct helper calls and7 abort controls per view. Eight selected definitions and five retained original prefixes; these are selection/linkage counts, not universal execution. UBSan and byte/frame assertions are finite captured GCC/ABI observations. Actual excluded ipv6SetAddr and link-local generator services abort; no successful provider is substituted.

History: the first generation had a duplicated loop anchor and setup1 rejected anonymous-union macro spelling. Both remain intact. Private adapter v5 supports only exact source-witnessed object-like struct/union tag aliases; its8 controls and imported effective bindings are retained. The accidental preflight1 command failed before input capture or child invocation; preflight2 is the real successful check. Native1 stopped before program execution on retained core/net.c netDefaultContext unused-variable during object compilation; native2 retains the strict rejection and applies only that unit warning exception. No substantive contract refinement or implementation repair was applied.

Reusable templates: /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/contracts/packages/router-advertisement-lifecycle/slaac-candidate-v2. Replay driver: /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/runners/packages/router-advertisement-lifecycle/slaac-candidate-v2/phase.py. Fresh read-only comparison: /home/moy/framac_by_llm_project/CycloneTCP/proof/frama-c/specs/runners/packages/router-advertisement-lifecycle/slaac-report-v2/validate_replay.py. Both final modes and native/readers/tests have separate full source/share/SDK/runtime/ELF captures. Initial assessment omitted compiler children/Python/Z3 extra libraries; the fresh final wrapper adds them prospectively and captures stdlib bytecode. Runtime preflight2/3 failures are preserved. Canonical publication and consumer invalidation remain root-owned.

Pending successors prepared only: slaacLinkChangeEvent and slaacGenerateLinkLocalAddr; fresh full dedup/lease confirmation precedes activation.
