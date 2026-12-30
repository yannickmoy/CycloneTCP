# NDP first-hop/router-list — local unreviewed investigation

Reviewed/accepted/certified: **false**. No production/model changes.

| Primary | Fresh Eva→WP | Fresh independent WP |
|---|---|---|
| ndpIsFirstHopRouter | 11/13 | 53/64 |
| ndpUpdateDefaultRouterList | 15/17 | 67/74 |

| Final helper/caller stage | Result |
|---|---|
| final1/caller-proofFirstHop | 23/45 |
| final1/caller-proofRouterUpdate | missing export |
| final1/context-ndpFindDestCacheEntry | 9/12 |
| final1/context-ndpFlushDestCache | 2/2 |
| final1/context-osGetSystemTime | zero goal export |
| final1/independent-ndpFindDestCacheEntry | 34/41 |
| final1/independent-ndpFlushDestCache | 4/8 |
| final1/independent-osGetSystemTime | 2/2 |
| final1/ordinary-ndpTick | missing export |

Stage inventory (not a synthetic proof aggregate): {'completed_wp': 19, 'incomplete_wp': 4, 'csv_files': 54, 'csv_rows': 151091}
21 effective controls; 6 ineffective: false-eva-ndpFindDestCacheEntry, false-eva-ndpIsFirstHopRouter, negative-10, negative-11, negative-8, negative-9. Ordinary challenges are classified separately.

Both final modes use one unchanged snapshot; initial assessment is separate. Required helper/model/caller obligations remain open, so dependency-closed E/W sets are empty.

## Scope

FirstHop: Measured8 destination-cache rows and2 router rows. All cache destination bytes initialized, stronger than actual first-match prefix minimum. Only first matching row nextHop bytes initialized; cache hit does not require router metadata. On miss all router lifetimes initialized and only nonzero lifetime address bytes initialized. nextHop may beNULL when miss and all router lifetimes0. All router suffix lifetime/address requirements on miss are conservative even if earlier router matches. Readonly and same-type aliases admitted; unspecified/zero cache destination is not silently treated as free.
RouterUpdate: Actual volatile clock before traversal. Every lifetime initialized; only finite nonzero/noninfinite rows require initialized timestamp and writable row. Destination-cache writable whenever any finite row, conservatively including actual unexpired cases. All0/infinite readonly contexts may leave timestamp/address/cache fields unused. Expiry copies actual global IPv6 unspecified constant, clears lifetime, then after traversal performs one actual full destination-cache flush. Postcondition permits unchanged lifetime or finite-to0 with zero address; it does not promise every expired row is cleared or a whole-object initialized result. Active frame conservatively admits all router address/lifetime fields and cache bytes; quiet frame assigns nothing.
Helpers: Fresh actual clock, first-match FindDestCache and FlushDestCache independently scheduled. Original Find all-cache-address domain retained and exact first-match/null posts added. Flush containing interface valid_read plus writable cache replaces whole-interface writable requirement; original byte-initialization post and actual cleared_bytes_initialized assertion remain obligations. No memset/returned-local initialization bridge, fabricated comparator, zero constant or imported prior proof.
Native: 420 completed positive primary calls/view:413 within candidate initialization/guard domain and7 source-defined prefix-only cache hits outside all-cache-address-init helper/primary domain. Four additional direct helper calls/view and5 actual-body false assertion aborts/view; nested helpers not counted as direct. Same-type member aliases only, partial/readonly unused-field inputs, initialized full-byte matrices. Captured GCC/x86_64/UBSan and nonconcurrent clock observations, not protocol/public-network or universal ABI/ownership proof. Five actual selected definitions/four prefixes are linkage counts, not universal execution. No backend replacement or fake successful logger/helper.
Callers: Two constructed modular primary callers, actual body Eva/From and original ndpTick independently selected. Fixture fill/cache loops have no helper specifications; their modular termination/frame/initialization obligations are harness gaps. Ordinary prefix-only cache first hit is source-defined but excluded by the stronger all-cache-address initialized specification; it is a constructed storage observation, not public/network reachability. General timer/send/route/callback ordinary caller closure remains unresolved.

## Evidence and replay

Exact argv, strict four-field goal records, lossless7CSV fields/multiplicity, selected From, warnings, controls and helper/caller schedules are in results.json and raw outputs. No synthetic aggregate report.

From snapshot CycloneTCP cwd: candidate2/setup.py --run BASELINE --out FRESH for zero-goal setup; phase_driver.py --run BASELINE --out FRESH --phase assess|controls|final for fixed analysis stages; native1/native_replay.py --run BASELINE --out FRESH for native. Use full_share_freeze_outputs.py with generated config/Why3 and all consumed baseline/AST/raw roots explicitly captured. final-tools/read_results.py --prefix FRESH_PREFIX --out FRESH [--baseline FRESH_BASELINE] [--expected ORIGINAL_RESULTS] is read-only and records genuine solver/property-status variance while checking command/complete-goal identities and CSV identity/multiplicity. Finalization is one-shot historical publication.

## Limitations

- Main C/H annotations and contract_interfaces discovered before generation. Central immutable publication/project-wide reverse consumer invalidation remains missing root-owned infrastructure. Lane-local publication/consumption/consumer manifests and two-consumer revision/stale/drop tests are not shared central reuse or proof acceptance.
- Initial actual Eva/From then saved-context WP assessment is distinct from fresh final actual Eva/From→WP and independent modular WP on one final immutable semantic snapshot. Missing/zero/timeouts are diagnostic; complete schedules require successful exit, nonempty exact goal counts and strict verdict/identity checks. Helper schedules are not additional primary completions.
- Typed union/byte-copy/memcmp/memset and constant/returned-local initialization, loop preservation, From and ordinary-caller cuts remain visible in raw warnings and obligations. Valid selected goals do not discharge unproved helper contracts or imply general API certification. No Bytes acceptance.
- Actual Eva uses the captured memcmp specification and reports unsupported ACSL logic function memcmp. Initial Find first/missing and caller first_match/alias_hit can become Invalid or Unknown; FirstHop router-lifetime invariant prunes a spurious miss branch on partial hit storage. These are retained model/precision and contract-evaluation limitations, not evidence that the actual C/native lookup violates first-match semantics. Context WP inherits this restricted/pruned assessment; no complete live-hit API coverage is inferred.
- Actual clock samples and timeCompare signed/unsigned arithmetic remain unchanged. No initialized-return post or numeric stable-clock abstraction is supplied. Native controlled systemTicks values are finite captured-ABI observations, not concurrent-clock proofs.
- FirstHop cache-hit and router-list reads use guarded domains. Logical predicate and dependency/model well-definedness is itself an obligation; source guards do not justify assuming a pointer or its bytes initialized. Conservative all-cache-address and miss-router-suffix domains exclude legitimate prefix-only early matches. Writable cache/row requirements conservatively exclude some legitimate unexpired readonly inputs.
- Initial and final CSV retain From statuses separately from WP, all seven fields, literal continuations and multiplicities. Only observed generated builtin-directory fields may normalize in fresh comparisons; genuine solver/property-status variance is recorded, not asserted equal. No synthetic aggregate report or reconstructed generated proposition text.
- False WP effectiveness requires named false_control goals not Valid. False Eva additionally requires the named source-bound alarm before any earlier alarm and own target nonbottom exit. Unknown/pruned/earlier-alarm controls remain ineffective; native false assertions do not repair formal consistency or helper gaps. Missing-precondition controls test the declared scope, which can exclude legitimate C inputs.
- Private late provider contracts are checked against consumed definition/declaration specs after complete types. These pending scoped contracts are not installed as general public API declarations. Ordinary ndpTick unselected dependencies preserve actual original contracts; no prior specialized UpdateNeighbor/route helper success imported.
- Setup1 strict negative14 misleading-indentation failure is preserved. Candidate2 adds braces only to that fixture loop; contracts/source/profile/other fixtures unchanged. Resolver1 used wrong source path core/net for netGenerateRandRange; resolver2 corrects only to core/net_misc. All failed captures closed unchanged; no substantive refinement.
- Native extracts five actual selected definitions and four original declaration/global prefixes; selection is not universal execution. Real libc memcmp/memset and actual IPv6 constant prefix retained; no backend substitutions. Full-byte matrix comparisons use initialized storage, partial cases inspect only initialized/reached fields, same-type member aliases only. GCC/x86_64/UBSan finite observations, not portable effective-type, protocol-valid/public-network or general allocation theorem.
- All751 installed shares, native SDK roots, source/header/config/resolved executable inputs plus actual recipe/AST/raw roots are frozen. This does not claim every OS file or dynamic plugin binary was hashed. The old automatic baseline may use Bytes; no positive certificate from baseline timeouts.

Captured31policy and15feature tests passed. No newly confirmed production defect. Next source preparations: ndpUpdatePrefixList and ndpUpdateAddrList, subject to fresh central/historical/lease dedup.
