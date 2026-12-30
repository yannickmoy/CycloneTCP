# Router Advertisement Start/Stop investigation

Reviewed/accepted/certified: **false**. Production source unchanged.

| Primary | Initial Eva→WP | Fresh final Eva→WP | Fresh independent WP |
|---|---|---|---|
| ndpRouterAdvStart | 31/33 | 31/33 | 122/132 |
| ndpRouterAdvStop | 5/5 | 5/5 | 77/77 |

| Final helper/caller stage | Result |
|---|---|
| final1/caller-proofStartFull | 13/22 |
| final1/caller-proofStartQuiet | 18/18 |
| final1/caller-proofStopQuiet | 15/15 |
| final1/context-ipv6CreateMulticastFilterEntry | 19/26 |
| final1/context-ipv6FindMulticastFilterEntry | 9/11 |
| final1/context-ipv6JoinMulticastGroup | 25/25 |
| final1/context-netLock | 2/2 |
| final1/context-netUnlock | 2/2 |
| final1/context-osAcquireMutex | zero goal export |
| final1/context-osReleaseMutex | zero goal export |
| final1/general-original-ndpRouterAdvStart | 24/42 |
| final1/general-original-ndpRouterAdvStop | 15/31 |
| final1/independent-ipv6CreateMulticastFilterEntry | 32/52 |
| final1/independent-ipv6FindMulticastFilterEntry | 27/36 |
| final1/independent-ipv6JoinMulticastGroup | 55/57 |
| final1/independent-netLock | 5/5 |
| final1/independent-netUnlock | 5/5 |
| final1/independent-osAcquireMutex | 1/1 |
| final1/independent-osReleaseMutex | 1/1 |

Stage inventory, not synthetic proof aggregate: {'completed_wp': 37, 'incomplete_wp': 4, 'csv_files': 89, 'csv_rows': 247962}
32 effective controls; 5 ineffective: controls1/false-eva-ipv6CreateMulticastFilterEntry, controls1/false-eva-ipv6FindMulticastFilterEntry, controls1/negative-0, controls1/negative-5, controls1/negative-6. Constructed ordinary challenges separate.
Both final modes use one unchanged snapshot. Assessment/From/native/caller stages remain separate. Dependency-closed E/W sets are conservative and conditional green does not certify the full API.

## Scope

primary: ["ndpRouterAdvStart", "ndpRouterAdvStop"]
Start: NULL and already-running with only reached running/netContext fields; active stopped contexts restricted to actual full multicast filter with no matching all-routers group. Readonly context/interface/netContext admitted where actual noRTOS bodies do not write. Start success, empty slot, existing-member and hardware/MLD paths excluded from this candidate, retained original diagnostics and finite native broader cases.
Stop: NULL or already-stopped; active send/leave/restoration excluded from candidate and separately attempted in original-source diagnostics and actual native source-error paths. No interface/settings/packet fields read in admitted stopped path.
helpers: Fresh actual noRTOS mutex/locks, no-match Find, full-table Create with unused multicastAddr includingNULL, invalid-group or full-table/no-member Join. New restricted interfaces replace original broader helper clauses, not inherited certificates.
full_table_metadata: Only 16 address bytes per reached fixed table row initialized; stale/uninitialized refcounts, MAC flags, filter/source/socket metadata unused in full/no-match error paths. No blanket initialization/separation/writability.
logic: Uses captured existing two-state logic memcmp{L,L}, not new equality axiom or bridge. Eva unsupported logic and Typed byte/union/init gaps retained.
callbacks: Actual broad successful Join/active Stop call arbitrary stack/backend/user callbacks; no preservation or success provider assumed. Lock/profile bodies actual.
callers: No production in-tree C caller of Start/Stop found beyond definitions. Constructed public-API callers and ordinary active challenges are labeled, not substituted for unavailable production callers.
native: Current exact profile only. Planned initial native scoped readonly/partial/error paths plus separately broad actual existing-group Start and active Stop with actual Send early source-address error and real Leave; no fabricated successful send.
native_observations: {"source_definitions": 18, "source_prefixes": 11, "admitted_primary_per_view": 37, "outside_primary_per_view": 217, "primary_per_view": 254, "helper_direct_per_view": 11, "abort_per_view": 21, "description": "37 restricted primary inputs including readonly/partial actual early/full-table errors;217 broader Start-success/active-Stop calls outside proposed primary domains. Real Send uses actual source-selection no-address error and real Leave; no successful send/provider. Active partial Stop lacks stronger original Select metadata and is outside all candidate closure. 13 excluded service bodies abort with direct controls, two reached boundaries, six finite false assertions. Source selection/linkage is not universal execution. UBSan/GCC captured ABI only. Actual net_misc/ethernet global prefixes provide NET_DEFAULT_TX_ANCILLARY and MAC_UNSPECIFIED_ADDR; no added executable helper bodies. Actual ndpDumpRouterAdvMessage definition selected under measured TRACE0; not a no-op replacement or debug-enabled theorem, no native call to it claimed."}

## Replay

From snapshot CycloneTCP cwd: candidate3/setup.py --run BASELINE --out FRESH; phase_driver.py --run BASELINE --out FRESH --phase assess|controls|final; native3/native_replay.py --run BASELINE --out FRESH. Use full_share_freeze_outputs.py with generated config/Why3 and all consumed recipe/AST/raw roots. final-tools/read_results.py --prefix FRESH_PREFIX --out FRESH [--baseline FRESH_BASELINE] [--expected ORIGINAL_RESULTS] is read-only and records genuine variance while checking command/goal/CSV identities. Finalizer is one-shot historical publication.

## Limitations

- Reviewed/accepted/certified=false. Local contract publication, consumption, parsed C/H checks and two-consumer revision/stale/drop fixture do not implement shared canonical reuse. Root owns central immutable publication and consumer invalidation; missing infrastructure remains explicit.
- Initial actual-body Eva/From→saved-context WP assessment is separate from fresh final Eva→WP and independent modular WP on one final frozen snapshot. Both target outcomes remain conditional on helper/model/caller closure. Nonempty successful reports with strict two/four-field identities are evidence; missing/zero/timeouts, inventories and selected-property successes are not whole-API certificates.
- Start candidate admits NULL, already-running with only reached running/netContext fields, and stopped with all eight multicast address rows initialized/full/no-match. Readonly context/interface/netContext and stale or uninitialized unused payload fields are legitimate in this no-write source domain. Successful joins, existing members, free slots and hardware/backend callbacks are outside this theorem. Stop admits NULL or already-stopped; active send/leave/restoration remain outside.
- Fresh no-RTOS mutex/lock, full-table Create, no-match Find and failed Join specifications are independently scheduled obligations. Actual C bodies, callbacks and source order retained. Only current original feature layout applies; IPv6/NDP/RouterAdv enabled, multicast8/socket16/group1/address3,noRTOS,trace0,MLD_NODE and MDNS_RESPONDER already disabled. No silent feature disabling or helper proof transfer.
- Even the stopped-only Stop WP success is conditional on exported Typed model hypotheses, including separation of context base storage from IPV6_LINK_LOCAL_ALL_ROUTERS_ADDR; this was not added to or independently established from the alias-permitting candidate. Raw body/callee WP closure is reported separately from unestablished model/From closure. Active Send/Leave paths are Dead in finite stopped contexts, not generally proved.
- Two-state memcmp logic is the captured existing model, not an added equality/initialization bridge. Typed byte/union/initialization and guarded-location well-definedness, result initialization, loop and From cuts remain explicit. No Bytes acceptance, model repair, inlining assumption or successful provider.
- Four helpers have directly matched C/H specifications; five use matched private provider declarations after complete types. Public-header propagation for those five remains unresolved. Effective parsed definition/provider/modular declarations were compared exactly. Existing original helpers and broader callbacks are not replaced with successful implementations.
- No production in-tree C caller of Start/Stop was found beyond definitions. Constructed public-API callers, actual-body finite contexts and two outside-domain challenges are labeled. Full-table fixture initializer has no imported modular post/frame/termination guarantee. General-original independent attempts retain original source contracts and all wider branches.
- Native254 primary calls/view comprise37 within the restricted primary domains and217 broader initialized or partial contexts outside them. Eleven direct helper calls/view and21 abort executions/view are separate. Existing-group Start and active Stop execute real Join/Update and actual Send→Select source-address failure then real Leave, without successful send/hardware substitutions. Active partial Stop has unused interfaces metadata and is outside stronger original Select requirements. Actual Stop ignores Send error, returns Leave error and leaves isRouter true; these are finite source-behavior observations, not classified implementation defects.
- Eighteen selected actual definitions/eleven global prefixes are linkage selection, not universal execution. UBSan/GCC captured ABI only. Initialized byte-pattern frame matrices do not establish portable pointer-representation or concurrency theorems. Actual volatile clock is retained; finite samples do not imply formal equality of multiple volatile reads. Thirteen excluded services abort, with direct controls and two reached boundary checks; six native false assertions remain finite.
- False WP efficacy binds named false_control nonvalid goals. Eva efficacy requires intended first invalid source/label alarm and own nonbottom target exit for false posts. Earlier Unknown/pruning is ineffective. Candidate precondition rejection may reject legitimate inputs outside the restricted theorem; early witnesses do not establish every active logical-domain consistency condition.
- All seven CSV fields, literal continuations, duplicate multiplicity and raw statuses are retained. From is separate from WP. Fresh comparison normalizes only actually observed builtin-directory names and records genuine solver/export/property variance. No synthetic aggregate report is a certificate.
- Baseline15s timeouts are diagnostics. Complete captures cover751 installed share files,native SDK roots,source/header/config/resolved executables and consumed recipe/AST/raw roots, not every OS file or dynamic plugin binary. Failed preparation and reader captures remain exact histories.
- Preparation corrections: candidate1 stopped during false-view generation because two identical specs existed in one unit; candidate2 targets the named function span. Candidate2 setup rejected unexpanded macro in adjacent range preprocessing token; candidate3 changes spacing only in four From ranges. Consumption merge checks succeeded before resolver failed on wrong clock header; corrected reader resolves os_port_none.h. Native fixture strict syntax rejected UINT_MAX without limits.h; fresh fixture stage adds only the include. Native1 then stopped before compilation/link/runtime on the nonexistent Common/endian.c path. Native2 selects actual cpu_endian.c and adds two original global prefixes for source-discovered Send constants; no native1 positive execution or solver replay. Native2 then failed linking the actual ndpDumpRouterAdvMessage; native3 adds that original trace0 definition, without a logger replacement or any native2 program execution. No substantive refinement or production executable change.

Captured31policy and15feature tests passed. No new concrete implementation defect established. Init/Deinit source preparations were sent to the coordinator before the current lease closed; fresh assignment/dedup required before activation.
