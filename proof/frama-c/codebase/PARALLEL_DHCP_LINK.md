# Parallel DHCP LinkChangeEvent operations

The coordinator replayed the actual IPv4/IPv6 link-change bodies, helpers, callers and controls. Exact coordinator counts, unresolved goal identifiers and any worker/coordinator variance are below and in the machine record. Both targets remain reviewed=false, accepted=false and certified=false. IPv6 target closure is modular and bounded; helper/model gaps prevent a full-target certificate.

The worker obtained IPv4 LinkChange 78/80 (RTE24/24), with two running frame goals open, and bounded IPv6 LinkChange 172/172 (RTE62/62). Actual IPv4 ResetConfig 77/77 and no-RTOS helpers 12/12 per profile close their selected obligations. DNS flush 4/7 retains zeroing/frame/memset goals. Preserved-link-local generation34/34 remains diagnostic because two Typed/Hoare union warnings persist. Targets retain missing calls, unknown nonterminating callback, recursive-decreases and unsupported function-pointer/alignment warnings. A NULL callback and protected later-read callback field exclude dispatch; this proves no arbitrary callback implementation or termination property. No Bytes result or installed model change is used.

NULL context returns without access. Non-NULL contexts initialize only reached interface/running/state/callback fields, with a NULL callback and writable state. Both read the interface pointer even when stopped; stopped branches require no interface pointee. No separate netContext initialization/value precondition is imposed on callback-free paths. Running IPv4 still inherits whole-context storage readability from ResetConfig, plus its actual address-index bound and writable interface. Running IPv6 needs reached manual-DNS/link-state fields, writable DNS only in automatic mode, and either link down or an existing valid permanent link-local address. It has NO IA lifetime/initialization restriction because this body does not flush/read IA. New address generation remains outside WP scope.

Field/region separation protects later-read interface/running/state/callback fields across reset/DNS writes, including the actual later callback dispatch read. Some address-entry/interface storage restrictions are conservative. IPv4 maps states at/above INIT_REBOOT to INIT_REBOOT, otherwise INIT. IPv6 maps six lease states to INIT_CONFIRM; RELEASE clears running and maps INIT even when stopped; others map INIT. IPv6 running writability is guarded by RELEASE. Neither target invokes ChangeState nor resets client timers on the bounded path.

Conditional worker callers close NULL 15/15, stopped15/15, manual 16/16 and automatic 16/16 in each profile, plus IPv6 stopped RELEASE15/15. False target posts remain 0/1 IPv4 and0/4 IPv6, ordinary same-field separation0/1 each, missing requirements39/42 each. Actual-body Eva retains automatic-DNS frame Unknowns and Dead excluded-callback successors. Existing ResetConfig From 9 manual/10 automatic are fixture-specific Valid checks, not universal proofs. No new From guarantee is added.

Fresh original/candidate native builds each pass 2,589 IPv4 or2,593 IPv6 checks with 272 real fixture-callback invocations, ASan/UBSan, preprocessing/token identity and complete-byte frames. Observing/mutating callbacks see state mapping before dispatch and the cached interface, can change context fields, and are followed by relocking the reread netContext. Those finite callback bodies are native examples, never WP providers. Timers remain unchanged without an intentional mutating callback. Seven invalid-domain controls fail with UBSan, including callback clearing netContext before real relock; two excluded multicast sentinels abort. Native new-link-local generation with NULL NIC/real clock lies outside the preserved-address proof domain.

Actual public ipv4LinkChangeEvent/ipv6LinkChangeEvent callers do additional address/NIC/backend/service work and can invoke ordinary paths outside these candidates; no general caller closure or remote-reachability claim follows. Earlier contract-extraction diagnostics remain preserved failures. All 22 real schedules have exact announced counts, unique goal/behavior identifiers and Valid verdicts on passed rows. Thirteen proof source/header identities preserve executable tokens; native-only common units have explicitly recorded historical annotation byte differences but equal tokens. Actual argv/configuration, selected properties, warnings and controls are compared independently.

Fresh input captures cover all 751 installed share files including .drv/.gen, their path sets and selected executable resolution, not a complete OS image. All 31 policy and15 feature tests pass after import. The [worker handoff](parallel-dhcp-link/WORKER_HANDOFF.md), [coordinator review](parallel-dhcp-link/coordinator-review.json) and [machine record](parallel-dhcp-link-results.json) retain exact domains and evidence. Private views/patches are not globally installed. Replay run_link_change.py from an isolated CycloneTCP root with --assets, fresh --run baseline and --out, wrapped in model_freeze_all.py. audit.py accepts the same fresh output for --proof and --native. Its prior-evidence guard and audit_coordinator.py intentionally reference preserved local history. Use one Frama-C process and one prover job.

| Schedule | Coordinator Valid/total | RTE Valid/total |
|---|---:|---:|
| independent-dhcpClientLinkChangeEvent | 78/80 | 24/24 |
| independent-dhcpv6ClientLinkChangeEvent | 172/172 | 62/62 |
| v4-no-rtos-helpers | 12/12 | 2/2 |
| v4-reset-helper | 77/77 | 29/29 |
| v6-no-rtos-helpers | 12/12 | 2/2 |
| v6-ll-helper | 34/34 | 17/17 |
| v6-dns-helper | 4/7 | 1/1 |
| v4-proofNull | 15/15 | 0/0 |
| v4-proofStopped | 15/15 | 0/0 |
| v4-proofManual | 16/16 | 0/0 |
| v4-proofAutomatic | 16/16 | 0/0 |
| v4-false-post | 0/1 | 0/0 |
| v4-missing | 39/42 | 0/0 |
| v4-false-separation | 0/1 | 0/0 |
| v6-proofNull | 15/15 | 0/0 |
| v6-proofStopped | 15/15 | 0/0 |
| v6-proofManual | 16/16 | 0/0 |
| v6-proofAutomatic | 16/16 | 0/0 |
| v6-proofRelease | 15/15 | 0/0 |
| v6-false-post | 0/4 | 0/0 |
| v6-missing | 39/42 | 0/0 |
| v6-false-separation | 0/1 | 0/0 |

Worker/coordinator differences: {}
