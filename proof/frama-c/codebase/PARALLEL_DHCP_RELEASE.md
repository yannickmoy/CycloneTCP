# Parallel DHCP Release operations

The coordinator replayed actual IPv4/IPv6 Release bodies with explicit bounded domains, helpers, callers and controls. Exact fresh outcomes and any worker/coordinator variance follow below. Both targets remain reviewed=false, accepted=false and certified=false. IPv6's target schedule itself retains two Typed union warnings and an unfinished state helper; a fully discharged modular count remains diagnostic.

Worker IPv4 Release was 128/129 (RTE 23/23), with final netUnlock requirement open. Bounded IPv6 was 120/120 (RTE 24/24), model-qualified. Actual UDP unregister 61/64 retains its callback/stored-interface RTE and loop invariant; ResetConfig 77/77 and no-RTOS locks 12/12 per profile close selected obligations. The real clock gives 2/2 with no exact volatile-time postcondition. Callback-free ChangeState gives 44/45, retaining initialization of the returned time local. Worker functional random-state checks gave 144/149 with five open assertions/RTE; they are not a security/randomness or universal helper certificate. Excluded send/reset branches are not closed by those counts.

NULL context returns INVALID_PARAMETER. Non-NULL contexts initialize reached netContext/running fields and inherit readable lock-stack storage. Already-stopped contexts need no initialized state/interface/timers/IA/callback and return without writes. IPv4 running BOUND/RENEWING/REBINDING states are excluded from WP. Other states admit NULL interface: actual UDP unregister's error is ignored before stop/INIT. Non-NULL interfaces use the guarded registry domain, initializing ports only for non-NULL callbacks and interfaces only for matching ports, with writable actual matches. Separation protects the final reread lock pointer and conservatively state/running versus the full registry.

IPv6 running non-BOUND states stop in INIT without reading interface/IA/timers/callback or unregistering UDP. BOUND is restricted to initialized zero IA valid lifetimes and NULL stateChangeEvent, with writable state/timestamp/timeout/retransmitCount. Unused IA addresses, interface and manual-DNS remain unconstrained. Actual ChangeState enters RELEASE, keeps running and sets timeout/retransmitCount zero. Release sends no packet directly. General live-address removal and callbacks remain outside WP scope. Missing calls, recursive/nonterminating callback warnings, unsupported alignment/function-pointer guards and deeper IPv6 union warnings remain recorded. No Bytes result or installed model change is used.

Worker modular callers are IPv4 NULL/stopped/other 20/20 and registry 19/21; IPv6 NULL/stopped/other 12/12 and bounded BOUND 13/13. False posts and ordinary same-field separation controls are 0/1 each. Missing-requirement groups 69/76 and 37/44 retain lock/state/registry/send/IA/callback failures. Actual-body Eva preserves Unknowns and Dead excluded branches. Existing UDP From gives one contextual Valid NULL-interface and two registry checks; no general send/reset/random From coverage or new target/clock/state guarantee is claimed.

Fresh original/candidate native builds each pass 1,483 IPv4 or 1,455 IPv6 cases, with 12 option callbacks or four state callbacks and zero UDP callbacks. Actual IPv4 SendRelease reaches UDP/IPv4 invalid-destination rejection, then Release ignores that error, resets configuration, unregisters and stops. Frames check real identification and interface/system outRequests writes with IPv4 statistics enabled. A cloned real transaction-ID state checks callsite behavior, not independent random-helper correctness. IPv6 finite tests remove a live interface address while retaining its IA lifetime and exercise state callbacks that mutate context before lock-pointer rereads. Those paths exceed the WP domain.

Seven invalid-domain subprocesses fail with UBSan; four exact-prototype excluded backends abort, never fabricate success and are absent from proof units. Native matrices use real linked packet/endian/checksum/UDP/IP/address bodies, strict builds, ASan/UBSan, preprocessing/token identity and complete-byte frames. No application callers exist in the captured tree beyond declarations/definitions; fixtures establish no deployment or remote reachability result.

Worker formal complete-01 had an IPv4 native link failure; native-02 corrected the fixture reference but failed an expected frame that omitted actual enabled statistics writes. Both failures are preserved. Native-03 corrects only fixture expectations. Fresh coordinator replay uses the corrected fixture in one full run; no source/feature changed or historical run is relabeled. Nineteen proof C/H identities match; historical dhcp_common.c/h and dhcpv6_common.c/h annotations differ but executable tokens match. The headers are formal inputs, so this is not an identical-input replay. Fresh coordinator headers omit twelve worker-only Dead SendRelease-to-dhcpAddOption preconditions in each of four IPv4 fixtures; all other selected rows match exactly. The source qualification retains both header/source versions, raw diffs, hashes and the rejected initial equality audit. The IPv4 common C body is native-only here; the IPv6 common C body is not an explicit Release proof/native unit. Neither missing Dead rows nor historical worker successes are imported as fresh proof evidence. The audit checks matched C/H/private contracts and critical proof/model identity across phases.

All 23 completed schedules are nonempty, match announced counts, have unique goal/behavior identifiers and Valid verdicts on passed rows. Actual argv/configuration/properties/warnings/controls and source hashes are independently compared. Fresh captures include all 751 installed share files including .drv/.gen, their paths and selected executable resolution, not a full OS image. All 31 policy and 15 feature tests pass after import.

The [worker handoff](parallel-dhcp-release/WORKER_HANDOFF.md), [coordinator review](parallel-dhcp-release/coordinator-review.json) and [machine record](parallel-dhcp-release-results.json) retain exact evidence. Private views/patches are not globally installed. Replay run_release.py from an isolated CycloneTCP root with --assets, fresh --run baseline and --out, wrapped in model_freeze_all.py. audit.py supports the same fresh output for --proof and --native; its prior-evidence guard and audit_coordinator.py intentionally reference preserved local history. Use one Frama-C process and one prover job.

| Schedule | Coordinator Valid/total | RTE Valid/total |
|---|---:|---:|
| independent-dhcpClientRelease | 128/129 | 23/23 |
| independent-dhcpv6ClientRelease | 120/120 | 24/24 |
| v4-no-rtos-helpers | 12/12 | 2/2 |
| v4-udp-helper | 61/64 | 21/23 |
| v4-reset-helper | 77/77 | 29/29 |
| v4-random-helpers | 143/149 | 85/88 |
| v6-no-rtos-helpers | 12/12 | 2/2 |
| v6-clock-helper | 2/2 | 1/1 |
| v6-state-helper | 44/45 | 19/20 |
| v4-proofNull | 20/20 | 0/0 |
| v4-proofStopped | 20/20 | 0/0 |
| v4-proofOther | 20/20 | 0/0 |
| v4-proofRegistry | 20/21 | 0/0 |
| v4-false-post | 0/1 | 0/0 |
| v4-missing | 69/76 | 0/0 |
| v4-false-separation | 0/1 | 0/0 |
| v6-proofNull | 12/12 | 0/0 |
| v6-proofStopped | 12/12 | 0/0 |
| v6-proofOther | 12/12 | 0/0 |
| v6-proofBound | 13/13 | 0/0 |
| v6-false-post | 0/1 | 0/0 |
| v6-missing | 37/44 | 0/0 |
| v6-false-separation | 0/1 | 0/0 |

Fresh coordinator functional random-state checks are 143/149. All fresh open goals are retained; earlier successes are not substituted.

Worker/coordinator differences: {"v4-proofRegistry": [{"behavior": null, "coordinator_passed": true, "goal": "typed_proofRegistry_call_dhcpClientRelease_running_registry_requires_5", "worker_passed": false}], "v4-random-helpers": [{"behavior": null, "coordinator_passed": false, "goal": "typed_netGenerateRandBit_assert_rand_feedback_2", "worker_passed": true}]}
