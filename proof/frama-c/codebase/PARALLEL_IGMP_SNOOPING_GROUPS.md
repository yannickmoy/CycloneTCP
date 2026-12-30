# Parallel IGMP snooping group operations

The coordinator replayed the actual CreateGroup/DeleteGroup bodies, FDB updater and router-port helper. Exact coordinator outcomes and any worker/coordinator variance follow below. Both targets remain reviewed=false, accepted=false and certified=false. Independent target goals still depend on call/assertion cuts and the unfinished FDB helper; a fully discharged Delete schedule is not a composed certificate.

Worker results were Create 177/180, Delete 29/29, FDB163/164 and router ports36/36:405/409 independent goals,128/128 emitted RTE. Create's exact180-goal inventory is covered by eight disjoint real schedules, keeping all invariants together. All 58 invariant and59 frame goals closed. The remaining goals are first-free preservation and two FDB domain requirements; FDB's checked nonempty-after assertion remains open. No count is borrowed from the Qed inventory or duplicate partitions. The earlier176-goal probe timed out without JSON; the intermediate partition attempt had renumbered raw IDs and was rejected. Final exact coverage uses unchanged substantive time limits.

The dynamic-table domain imposes no global numPorts<=32 bound. Accepted matching group ports require their actually shifted position<=32; zero/out-of-range group ports take a safe CPU-bit branch. Scanned router flags at indices>=32 must be FALSE and all reached flags initialized. Safe guarded33/40/255-port fixtures do not certify every configuration accepted by Init.

Create returns on zero/full tables before reading interface/ports/driver. Group states are initialized, while a free slot's old address/port can remain uninitialized. Successful creation requires writable table storage separated from the context/interface/read port regions/non-NULL driver; its frame permits the three updated fields across the table and does not prove preservation of every other address. Delete needs no old group state or membership, but reads initialized address after its state write. Exact table rows or separated standalone objects are admitted; partial overlaps and clobbering later-read context/interface/table/driver regions are excluded.

FDB always reads interface/driver. A no-match path needs only a NULL delete hook and no port reads; a matching path needs only a NULL add hook. Unselected hooks may remain uninitialized or non-NULL. A NULL driver requires no initialized hook fields. No selected body/helper path uses a timer, clock or lock. These are explicit absent-hook domains; no successful hardware backend provider is fabricated.

The worker modular caller was638/640 with 534/536 requirements, retaining high-index router-flag requirements. From gives 7/9 contextual Valid clauses with two router-result Unknowns. Actual Eva380 Valid/55 Unknown/40 Dead and combined52/54 with 407 Valid/43 Unknown/40 Dead remain qualified; Dead branches do not cover excluded callbacks. False-post controls 0/2 and0/1 and13 rejected caller preconditions retain their exact raw reports. Unsupported guards and all model warnings remain in the coordinator audit.

Each original/candidate native build executes 458,755 Create and458,755 Delete calls with byte frames and UBSan. A distinct finite all-32-bit-position supplement executes 256 of each per build; it is not added to proof counts. Twelve abort controls verify excluded backend hooks. Six actual Init(33)→Create/Delete/router executions reach shift-by32 UB. These extend the existing port-mask boundary family: IGMP_PORT_MAPS.md and its original defect record remain unchanged. No general public-call or runtime-fix claim follows.

Full source/token/preprocessing identities, actual command arguments, configuration, selected properties, exact schedules and controls are independently checked. All fresh stages capture all 751 installed share files, path sets and selected executable resolution; this is not a full OS image. The unused historical worker igmp_host.c annotation differs in bytes but has identical executable tokens and is absent from these proof/native units. Consumed dependencies match. Earlier failed evidence and archive guards remain immutable. The worker bit-only supplement omitted its generated baseline net_config.h from the outer freeze and had no inner freeze, so that historical supplement remains provenance-qualified. The fresh coordinator bit-only outer freeze explicitly captures the header; the main proof inner capture also captures it. This does not extend historical coverage retroactively. All 31 policy and15 feature tests pass after import.

The [worker handoff](parallel-igmp-snooping-groups/WORKER_HANDOFF.md), [coordinator review](parallel-igmp-snooping-groups/coordinator-review.json) and [machine record](parallel-igmp-snooping-groups-results.json) retain exact domains and evidence. Private views/patches are not globally installed. From an isolated CycloneTCP root, wrap replay.py and bit_replay.py in full_share_freeze.py and model_freeze_all.py, using fresh --run baseline and --out directories. Capture why3.conf and native/Frama command files via --config. The original validator remains unchanged; validate_coordinator.py adapts only historical paths, adds fresh captures and checks Valid verdicts, while audit_coordinator.py independently compares worker/root evidence. These audits intentionally reference preserved local history. Use one Frama-C process and one prover job.

| Schedule | Coordinator Valid/total | RTE Valid/total |
|---|---:|---:|
| independent-igmpSnoopingCreateGroup | 177/180 | 24/24 |
| independent-igmpSnoopingDeleteGroup | 29/29 | 3/3 |
| independent-igmpSnoopingUpdateStaticFdbEntry | 163/164 | 85/85 |
| independent-igmpSnoopingGetRouterPorts | 36/36 | 16/16 |
| combined | 52/54 | 0/0 |
| modular-caller | 638/640 | 16/16 |
| negative-false-igmpSnoopingCreateGroup | 0/2 | 0/0 |
| negative-false-igmpSnoopingDeleteGroup | 0/1 | 0/0 |

Worker/coordinator differences: {}
