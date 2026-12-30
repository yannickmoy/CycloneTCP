# Parallel DHCP server stop and deinitialization

The coordinator replayed the actual Stop/Deinit candidates, helpers, callers, controls and native fixtures. Both targets remain reviewed=false, accepted=false and certified=false. Exact fresh outcomes follow below; remaining helper, memset, unlock and caller obligations prevent complete certificates.

Stop accepts NULL without storage requirements. A non-NULL stopped context still locks/unlocks but needs no initialized interface and may be read-only. Running requires a writable running flag and initialized interface pointer, including NULL. The actual unregister error is ignored before clearing running. Non-NULL registry paths inherit helper storage requirements and protect the context net-pointer field from matching callback writes, because unlock rereads it. No blanket context/table separation or unused parameter/binding initialization is assumed. The final running write may overlap registry bytes; preservation postconditions are conditional on separation from that write.

Deinit has no stopped/running precondition. It locks, caches interface, clears the attachment, rereads net for unlock, then clears the whole context. Only reached pointers and required storage/attachment separation are assumed. It performs no unregister call. The candidate retains the approved memset-specification boundary and Typed byte/structure initialization gaps; native clears do not discharge those obligations.

The worker reported Stop 65/66 with 12/12 emitted runtime checks, Deinit 33/37 with 11/11 runtime checks, no-RTOS helpers 12/12 and UDP unregister 62/64 with 21/23 runtime checks. The UDP console's 64/66 includes separate Terminating/Unreachable entries and is not the exported proof count. The coordinator audits the real JSON schedule, exact IDs and Valid verdicts, and records fresh solver variance. Unsupported alignment/function-pointer checks and emitted byte-pointer/degenerated warnings remain explicit. Other model limitations remain even without a union warning.

Modular callers remain conditional on unfinished target/helper contracts. Stop→Deinit retains initialization requirements that the Stop contract does not re-establish. Actual-body Eva preserves Unknown and Dead rows; unexecuted successors are not coverage. Finite UDP From checks include vacuous empty-registry writes and do not provide a target dependency theorem. Both false-post controls, same-field false separation and missing-requirement controls remain in the evidence. Repository caller search found declarations/definitions only; external applications are outside this investigation.

Each original/candidate native build performs 42,547 assertions across 8,976 actual Stop/Deinit calls with callbacks=0. They exercise partial initialization, read-only stopped state, distinct lock/registry objects, registry frames, attachment canaries and permitted overlap diagnostics. Six invalid-domain controls fail under UBSan and two excluded IPv6 backends abort. Actual Init→Start→Deinit retains a callback/parameter entry in a disjoint UDP registry while clearing the context; Stop→Deinit clears the callback. This is a finite lifecycle observation, not a later-dispatch, lifetime or external-reachability claim. Actual protocol callback code is linked but never invoked.

Thirteen original/view C/H pairs preserve executable tokens and original/candidate preprocessing. Four historical common C/H annotation differences are preserved with both versions and diffs; fresh selected-property differences are audited. Source/header/configuration/task and all 751 installed share inputs remain stable. The earlier native wrapper's omitted selection metadata and the corrected audit list/tuple bug remain historical diagnostics; fresh native replay uses the corrected metadata capture. This does not capture the entire operating system or transitive libraries. All 31 policy and 15 feature tests pass after import; production source is unchanged.

See the [worker handoff](parallel-dhcp-server-stop/WORKER_HANDOFF.md), [coordinator audit](parallel-dhcp-server-stop/coordinator-review.json) and [machine record](parallel-dhcp-server-stop-results.json). Replay prepared `run_server.py` and `run_native_complete.py` with a fresh Stop/Deinit baseline and fresh outputs, wrapping both in `model_freeze_all.py`. Do not regenerate prepared views during frozen runs. The coordinator audit retains its local historical paths and assumptions.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| complete/false-separation | 0/1 | 0/0 |
| complete/missing | 51/63 | 0/0 |
| complete/proofStopNull | 16/16 | 0/0 |
| complete/proofStopThenDeinit | 23/25 | 0/0 |
| complete/proofEmptyRegistry | 17/17 | 0/0 |
| complete/independent-dhcpServerDeinit | 33/37 | 11/11 |
| complete/udp-helper | 61/64 | 21/23 |
| complete/proofStopped | 17/17 | 0/0 |
| complete/independent-dhcpServerStop | 65/66 | 12/12 |
| complete/proofRegistry | 16/18 | 0/0 |
| complete/proofDetach | 11/11 | 0/0 |
| complete/proofNullInterface | 17/17 | 0/0 |
| complete/dhcpServerDeinit-false-post | 0/1 | 0/0 |
| complete/proofDeinitNull | 10/10 | 0/0 |
| complete/no-rtos-helpers | 12/12 | 2/2 |
| complete/dhcpServerStop-false-post | 0/1 | 0/0 |

Only exported JSON schedules count as proof evidence; UDP console terminating/unreachable extras are recorded separately.

Goal outcome differences: {"complete/proofRegistry": [{"behavior": null, "coordinator_passed": false, "goal": "typed_proofRegistry_call_dhcpServerStop_running_registry_requires_ports_read", "worker_passed": true}, {"behavior": null, "coordinator_passed": false, "goal": "typed_proofRegistry_call_dhcpServerStop_running_registry_requires_interfaces_read", "worker_passed": true}], "complete/udp-helper": [{"behavior": null, "coordinator_passed": false, "goal": "typed_udpUnregisterRxCallback_loop_invariant_7_preserved", "worker_passed": true}]}

Stage status differences: {}

Warning differences: {}
