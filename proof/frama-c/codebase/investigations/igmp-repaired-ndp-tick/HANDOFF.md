# NDP tick investigation

Reviewed/accepted/certified: **false**. Production source unchanged.

| Primary | Initial Eva→WP | Fresh final Eva→WP | Fresh independent WP |
|---|---|---|---|
| ndpTick | 5/9 | 4/9 | 90/101 |

Initial candidate1 final trial: independent 90/101; context 4/9. Both caller trials retained separately.

| Final helper/caller stage | Result |
|---|---|
| final2/caller-proofTick | missing export |
| final2/context-ipv6GetLinkLocalAddrState | zero goal export |
| final2/context-ndpChangeState | 2/2 |
| final2/context-ndpUpdateAddrList | 28/28 |
| final2/context-ndpUpdateDefaultRouterList | 10/10 |
| final2/context-ndpUpdateNeighborCache | 34/35 |
| final2/context-ndpUpdatePrefixList | 8/8 |
| final2/context-netGenerateRandRange | 2/2 |
| final2/context-osGetSystemTime | zero goal export |
| final2/independent-ipv6GetLinkLocalAddrState | 6/6 |
| final2/independent-ndpChangeState | 10/10 |
| final2/independent-ndpUpdateAddrList | 163/163 |
| final2/independent-ndpUpdateDefaultRouterList | 52/52 |
| final2/independent-ndpUpdateNeighborCache | 191/193 |
| final2/independent-ndpUpdatePrefixList | 50/50 |
| final2/independent-netGenerateRandRange | 19/19 |
| final2/independent-osGetSystemTime | 2/2 |
| final2/ordinary-netTick | missing export |

Stage inventory, not synthetic proof aggregate: {'completed_wp': 57, 'incomplete_wp': 10, 'csv_files': 146, 'csv_rows': 496299}
Per-phase control counts: {'controls1': {'effective': 31, 'ineffective': 4}, 'controls2': {'effective': 31, 'ineffective': 4}}. 62 effective control executions across both snapshots; 8 ineffective: controls1/false-eva-ndpTick, controls1/false-eva-ndpUpdateNeighborCache, controls1/negative-7, controls1/negative-8, controls2/false-eva-ndpTick, controls2/false-eva-ndpUpdateNeighborCache, controls2/negative-7, controls2/negative-8. Constructed ordinary challenges separate.
Both current final2 modes use one unchanged successor snapshot. Initial assessment/final1 remain distinct prior theorem/context histories; raw successes are not transferred. Genuine solver variance retained; helper/model/caller cuts remain, so dependency-closed E/W sets are empty.

## Scope

Primary: Actual initial solicitation scheduling or no-send branches plus four actual maintenance calls, in source order. Linkstate initialized; router/state/count/advertisement/DAD/delay/netContext reads guarded. Linkdown/router/not-preferred can leave solicitation metadata unused. Count0 with DAD already done schedules timeout0; otherwise only maxDelay<=minDelay is admitted and actual netGenerateRandRange returns min. NULL netContext is legitimate in this degenerate branch. Count>max or rtrAdvReceived true admitted; false-advertisement retransmission branch excluded even when not expired. Timestamp write precedes later DAD/delay reads; no blanket separation or stable-clock assumption. Guarded frame and scheduled/delay/initialized-output/state posts remain obligations.
Maintenance: Eight neighbor states initialized and restricted NONE/permanent/stale. Permanent/stale tables may be readonly, address/queue/timer payload unused. NONE is not quiet: actual ndpChangeState stores timestamp and state; such entries require whole-entry writability and separation from systemTicks. Three address states initialized, other fields guarded: tentative only linkdown; preferred/deprecated permanent or appropriate infinite lifetime. Prefix/router two rows each require initialized lifetime0/infinite only; unused addresses/timestamps/length metadata remain unconstrained. Active finite timers and backend transitions excluded, not silently certified.
Helpers: Nine fresh interfaces including primary; clock, state change, getter, degenerate range, four maintenance helpers scheduled callee-first. Actual volatile clock implementation retained without result-initialization bridge. Getter NULL returns INVALID without context reads; range max<=min needs no context validity/read. General random generation not investigated and no crypto/security objective. Prior helper successes are historical, not imported.
Callers: Actual-body finite Eva/From and one modular constructed primary entry plus actual netTick independent source attempt. The fixture partial initialization helper has no imported post/frame/termination guarantee, so modular harness cuts remain. netTick has broader dynamic interface, callback and protocol branches; its inclusion is an attempt, not public-path closure. Constructed send/finite-prefix challenges are outside proposed domain and are not positive backend executions.
Native: {"description": "171 admitted primary calls/view,10 direct helper calls/view; all initialized matrix frame comparisons separate from sparse readonly/partial cases. Nine real excluded calls abort, nine direct and nine reached controls outside candidate domain, four finite false controls/view. No successful provider or general API/network claim. Actual clock single-thread observations do not imply volatile sample equality in proof.", "source_definitions": 9, "source_prefixes": 6, "primary_per_view": 171, "helper_direct_per_view": 10, "abort_per_view": 22}

## Replay

From snapshot CycloneTCP cwd: candidate2/setup.py --run BASELINE --out FRESH; phase_driver2.py --run BASELINE --out FRESH --phase assess|controls|final; native2/native_replay.py --run BASELINE --out FRESH. Use full_share_freeze_outputs.py with generated config/Why3 and all consumed recipe/AST/raw roots. final-tools/read_results.py --prefix FRESH_PREFIX --out FRESH [--baseline FRESH_BASELINE] [--expected ORIGINAL_RESULTS] is read-only and records genuine variance while checking command/goal/CSV identities. Finalizer is one-shot historical publication.

## Limitations

- All results are source/profile-bound candidates; reviewed/accepted/certified=false. Lane-local publication, consumption, parsed C/H checks and two-consumer revision/stale/drop fixture do not implement shared canonical reuse. Root owns central immutable publication and consumer invalidation. Missing global infrastructure is explicit.
- Initial Eva/From→saved-context WP assessment is distinct from fresh final Eva→WP and fresh independent modular WP on one final frozen snapshot. Both target outcomes remain conditional on helper/model/caller closure. Nonempty successful reports with exact two/four-field identities are evidence; missing/zero/timeouts, inventories and selected-property success are not API certificates.
- Typed aggregate/initialization and guarded-location well-definedness, volatile returned-local initialization, loop preservation, unknown callee/model checks and From are retained. No Bytes acceptance, initialized-return bridge, inlining assumption or successful provider.
- This restricted theorem excludes general solicitation retransmission, nondegenerate random delay, most neighbor timer states, DAD/linkup, finite preferred/deprecated/prefix/router expiry and callbacks. First branch writes and subsequent field rereads are preserved; annotations alone do not prove later-field avoidance or callback preservation.
- Measured original profile: IPv6/NDP enabled,8 neighbors/3 addresses/2 prefixes/2 routers, noRTOS, trace0, MLD_NODE and MDNS_RESPONDER already disabled, no state hooks. No silent feature changes or transfer to other layouts.
- Native1 was executed on candidate1; no candidate2 C-program execution is claimed. Fresh final-candidate full-flag preprocessing/dependencies match every initial native unit byte-for-byte, and all executable C/H tokens are unchanged. The new state initialization contract still needs its separate formal proof. Native171 admitted primary calls/view,10 direct helpers/view and22 abort executions/view are finite GCC/ABI/UBSan observations. Matrix168 uses fully initialized object bytes and exact frames; three partial/readonly calls inspect only reached fields. Nine excluded services abort, with direct and reached controls; four finite false controls are separate. Nine selected definitions/six prefixes are linkage selection, not universal execution. Single-thread native clock samples do not imply equality of volatile samples in formal semantics.
- False WP efficacy binds named false_control nonvalid goals. Eva efficacy additionally binds intended first invalid alarm/source/line and own nonbottom target exit for false posts. Earlier Unknown/pruning remains ineffective. Candidate-precondition rejections may reject legitimate excluded inputs. Early false witnesses do not establish consistency of every active formal union/alias clause.
- All seven CSV fields, literal continuations, duplicate multiplicity and raw statuses are retained; From is separate from WP. Fresh comparison normalizes only observed builtin-directory names and records genuine solver/export/property-status variance.
- Original15s automatic baseline has wall timeout and generated-entry Eva tool error; it is diagnostic only. Full captures cover all751 installed share files, native SDK roots, source/header/config/resolved executables and consumed recipe/AST/raw roots, not every OS file or dynamic plugin binary.
- Preparation source review corrected the tentative no-write treatment of NONE before generation. Actual ndpChangeState effects are included. Unexecuted resolver draft source path for ndpUpdateNextHop was corrected with preserved bytes/diff. Native-setup1 strict compile rejected only the abort-only ipv6RemovePrefix parameter type size_t versus actual uint_t before any native execution or substantive proof. Fresh native2 changes that spelling only; setup2 and unchanged planned substantive stages remain separate. The single successor adds only an independently checked initialized-state post to ndpChangeState, preserving input domain/frame/body; no timestamp or clock result initialization guarantee. Diagnostic Qed193 goals match old raw four-field inventory but are not portfolio evidence. All initial final1 results remain historical, not borrowed into final2. No old proof reclassification or production implementation edits.

Captured31policy and15feature tests passed. No new concrete implementation defect established in this batch; prior separate prefix-alias repair remains independently submitted. Further nonpacket lifecycle targets require fresh queue/lease dedup.
