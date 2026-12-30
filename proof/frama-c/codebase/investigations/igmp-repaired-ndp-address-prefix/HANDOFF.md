# NDP address/prefix lifetime investigation

Reviewed/accepted/certified: **false**. Original production source unchanged in proof snapshot.

| Primary | Initial Eva→WP assessment | Fresh final Eva→WP | Fresh independent WP |
|---|---|---|---|
| ndpUpdatePrefixList | 15/17 | 15/17 | 69/73 |
| ndpUpdateAddrList | 21/34 | 16/34 | missing export |

| Final helper/caller stage | Result |
|---|---|
| final1/caller-proofAddress | 17/32 |
| final1/caller-proofPrefix | 31/54 |
| final1/context-ipv6ChangeAddrState | zero goal export |
| final1/context-ipv6CompPrefix | 2/2 |
| final1/context-ipv6RemovePrefix | 11/12 |
| final1/context-osGetSystemTime | zero goal export |
| final1/independent-ipv6ChangeAddrState | 6/6 |
| final1/independent-ipv6CompPrefix | 45/49 |
| final1/independent-ipv6RemovePrefix | 42/45 |
| final1/independent-osGetSystemTime | 2/2 |
| final1/ordinary-ndpTick | missing export |

Stage inventory, not a synthetic proof aggregate: {'completed_wp': 21, 'incomplete_wp': 6, 'csv_files': 67, 'csv_rows': 220938}
32 effective controls; 2 ineffective: negative-14, negative-19. Constructed ordinary challenges separate.
Both fresh final modes use one unchanged snapshot. Initial assessment is a distinct execution; any genuine solver/status variance is retained without borrowing successes. Required helper/model/caller cuts remain, so dependency-closed E/W sets are empty.

## Scope

Prefix: Two measured rows. Actual volatile clock sampled before table reads. Every validLifetime initialized; only finite nonzero/noninfinite rows require timestamp. All0/infinite permits readonly partial contexts and unused prefix/length/permanent fields. Any finite row conservatively requires whole-interface writability and all prefix address/length/permanent metadata initialized, preserving original RemovePrefix requirements even when an actual row is unexpired or unused. No blanket interface/output separation. Actual alias into entry.prefix is admitted. Post permits unchanged lifetime or previous live→0 with zero address/length, not expiry equivalence or original-key match preservation. Quiet frame assigns nothing; active frame lists prefix/length/lifetime arrays.
Address: Three measured rows, state initialized, remaining inputs guarded. Tentative admitted only with link down; permanent preferred/deprecated avoids lifetime reads; nonpermanent preferred reads preferredLifetime and finite timestamp, then actual state-change helper. Nonpermanent deprecated admitted only with infinite validLifetime. Partial preferred→deprecated may leave validLifetime unused/uninitialized in this invocation; no next-tick invariant or whole-object initialization promised. Prefix loop transition and suffix guarded-domain invariants do not assume initialized unused fields. Quiet readonly domain retained; active state-only frame. DAD/random/send, finite deprecated removal and callback configurations remain excluded/unproved.
Helpers: Fresh actual clock, ipv6CompPrefix, ipv6RemovePrefix and ipv6ChangeAddrState scheduled before primaries. CompPrefix original <=128 conditional operand requirements and bit assertions retained; length0/no reads and >128/no reads preserved. Remove retains its original strong whole-interface/input16byte/whole-table metadata/global-constant requirements, with a new per-row unchanged-or-cleared transition post and invariant independently attempted. That post does not preserve the original aliased search key or claim intended matching semantics. ChangeAddrState original no-hook specification retained with labels; actual helper does not read clock. No initialized-return, memcpy/memcmp/union or provider bridge.
Callers: Actual-body finite Eva/From, two constructed modular primary entries and ordinary ndpTick independently selected. fillPrefixes and fixture loops have no helper contracts, so modular harness termination/frame/initialization cuts remain explicit. Constructed partial length0 Prefix case is legitimate source behavior outside stronger active metadata requirements; deprecated finite Address challenge is an excluded constructed precondition test, not a fully initialized positive backend execution.
Native: {"restricted_primary_calls_per_view": 490, "outside_stronger_domain_primary_calls_per_view": 1, "direct_helpers_per_view": 7, "false_assertion_aborts_per_view": 6, "direct_excluded_aborts_per_view": 4, "reached_excluded_aborts_per_view": 4, "source_definitions": 6, "source_prefixes": 4, "finite_only": true, "partial_field": "No uninitialized padding comparison in partial fixtures; full-frame comparisons use memset-initialized objects. Preferred\u2192deprecated does not initialize unused validLifetime. Outside length0 prefix has uninitialized unused address and inactive metadata excluded by candidate.", "alias": "Fully initialized source-defined input alias through UpdatePrefix\u2192RemovePrefix, distinct infinite zero-prefix removal is behavior characterization pending actual run, no protocol/network reachability.", "backend": "Excluded four actual callees represented by abort-only boundaries; no successful return can execute. No callback macros in measured profile; MLD/MDNS disabled already in captured profile.", "native_system": "Captured GCC/ABI/UBSan finite observations; no general initialization/padding/provenance theorem."}

## Functional finding

Actual fully initialized UpdatePrefix→RemovePrefix alias witness removes a distinct infinite ::/64 prefix after expiring fd00::/64. A separately tested private bounded-byte lazy-snapshot repair is in /home/moy/framac_parallel_repaired_20261228_082231/worker-igmp/fixes/ipv6-remove-prefix-input-alias. No shared installation, network reachability or repaired proof acceptance claim.

## Replay

From snapshot CycloneTCP cwd: candidate2/setup.py --run BASELINE --out FRESH; phase_driver.py --run BASELINE --out FRESH --phase assess|controls|final; native1/native_replay.py --run BASELINE --out FRESH. Each must use full_share_freeze_outputs.py with generated config/Why3 and all consumed recipe/AST/raw roots. final-tools/read_results.py --prefix FRESH_PREFIX --out FRESH [--baseline FRESH_BASELINE] [--expected ORIGINAL_RESULTS] is read-only and records genuine status variance while checking command/goal/CSV identities. Initial assessment is not final evidence. Finalizer is one-shot historical publication.

## Limitations

- Candidate local publication/consumption/consumer manifests and parsed C/H checks are not shared central reuse. Current main source/contract_interfaces discovery preceded generation; root-owned immutable canonical publication and automatic project-wide reverse invalidation remain missing infrastructure. Root owns integration and affected-consumer invalidation.
- Initial actual Eva/From then context WP assessment is distinct from fresh final actual Eva→WP and independent modular WP on one final frozen snapshot. Both target outcomes remain conditional on helper/model/caller closure. Nonempty successful reports with strict identities are proof evidence; missing/zero/timeouts, inventories and selected-property successes are not whole-API certificates.
- Typed aggregate/union/initialization, actual volatile clock return initialization, loop preservation, unknown callee/model checks and From remain open where recorded. Captured memcmp logical-model evaluation warnings and pruned Eva paths are preserved, not repaired by native results. No Bytes acceptance, initialized-return bridge, invented provider or source change in these proof views.
- The stronger active Prefix metadata/domain excludes ordinary partial and readonly-unexpired cases. Address excludes legitimate DAD and finite deprecated-removal calls. Valid helper goals or annotations alone do not prove later-field avoidance, caller requirements, original callback effects or general API behavior.
- The measured profile has IPv6/NDP enabled, three addresses/two prefixes, noRTOS, trace0, MLD_NODE and MDNS_RESPONDER already disabled, and no state hooks. These were measured rather than forced; no inactive-feature result transfers to other layouts.
- Native490 admitted primary calls/view, one additional partial length0 case outside stronger metadata scope, seven direct helpers/view and14 aborts/view are finite GCC/ABI/UBSan observations. Four excluded services are abort-only, with direct and reached controls; no successful replacement. Six extracted definitions/four global prefixes are linkage selection, not universal execution. Partial fixtures inspect only initialized/reached fields; byte-frame comparisons use fully initialized storage.
- Native alias witness demonstrates distinct infinite ::/64 removal after expired fd00::/64 via actual UpdatePrefix→RemovePrefix and a fully initialized context. This is a concrete functional finding under constructed source-valid storage, not a claim about packet acceptance or network reachability. Private repair is separately recorded and tested; original-source proof outcomes do not carry to a repaired body.
- False WP effectiveness requires the actual named nonvalid false-control goals. False Eva additionally binds source/line, first named invalid alarm and own nonbottom target exit. Earlier alarms, Unknown or pruning remain ineffective. Candidate-precondition controls may reject legitimate inputs outside the stronger proposed theorem. False-post Eva witnesses first reach quiet/early entries; these do not establish satisfiability of every active union/alias clause. Finite native active cases do not establish formal memory-model consistency.
- All seven CSV fields, literal continuations, duplicates and statuses are retained; From is distinct from WP. Fresh comparison normalizes only observed builtin-directory fields and preserves other fields/multiplicity; genuine solver/export/property-status variance is recorded.
- Profile1 raw compiler dump was correct; its first metadata reader used cross-line whitespace and missed a valueless-guard-adjacent macro. Profile2 read retained raw literally without rerunning compiler. Candidate1 generation failed token identity because removing guarded ACSL changed recognized annotation-only guard handling; candidate2 retains direct matched public C/H for ChangeAddrState. Bodies/contracts/loops/fixtures otherwise unchanged. All histories retained; zero substantive refinements.
- Original automatic baseline timeouts are diagnostic. Full captures include all751 installed share files, native SDK roots, source/header/config/resolved executables and consumed recipe/AST/raw roots. This does not claim every OS file or dynamic plugin binary was captured.

Captured31policy and15feature tests passed. Next source preflight skips already-reviewed SelectDefaultRouter/SelectNextHop; ndpTick remains the remaining unreviewed lifecycle candidate, subject to fresh dedup.
