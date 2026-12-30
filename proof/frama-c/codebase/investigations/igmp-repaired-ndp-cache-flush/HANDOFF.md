# NDP queued/neighbor cache flushing — local unreviewed investigation

Reviewed/accepted/certified: **false**. No production/model changes.

| Primary | Fresh Eva→WP | Fresh independent WP |
|---|---|---|
| ndpFlushQueuedPackets | 16/16 | 62/62 |
| ndpFlushNeighborCache | 21/23 | 45/49 |

Both final modes use one unchanged final snapshot; initial assessment remains distinct. Dependency-closed E/W sets are empty; conditional green goals are not general API closure.

## Scope

Queued: Interface argument is genuinely unused and may be NULL. Only INCOMPLETE reads queue count/contents; non-INCOMPLETE permits unread count/queue data until count is cleared. INCOMPLETE count is bounded by measured2; nonempty queues require initialized retry counter and owned writable freeable zero-chunk NetBuffer descriptors. Only high retry count requires initialized NULL source-interface; no generic ICMP callback. Buffer maxChunkCount/chunks remain unused. Distinct allocation bases preserve entry/table and later buffer ownership. This excludes legitimate normal nonzero-chunk packet buffers and aliases that invalidate later reads.
Neighbor: Measured8 rows, initialized reached states; all-PERMANENT permits readonly containing interface and unused metadata. Only non-PERMANENT rows need writable storage and scoped queue inputs. Real ChangeState takes actual volatile clock samples. Conditional explicit free sets and conservative table state/timestamp/count frame; no whole-object or padding-init theorem.
Helper chain: Actual osFreeMem -> libc free, memPoolFree, zero-length/chunkCount0 SetLength, BufferFree, ChangeState and clock have freshly selected schedules. No alloc/free/clock-result initialization or successful backend bridge. Newly narrowed helper contracts are separate limited obligations and general public callers remain open.
Native: 269 primary calls/view,266 restricted-domain initialized/partial/readonly examples plus3 real nonzero-chunk disposal observations outside formal scope;8 direct helper calls/view and5 abort controls/view.15 selected definitions4 actual source prefixes are linkage counts, not universal execution. UBSan/GCC x86_64 finite byte-frame observations; malloc success asserted only for finite runtime fixtures, no allocator theorem.
Callers: Constructed proofQueue/proofNeighbor modular schedules and actual original ndpLinkChangeEvent separately selected. Ordinary packet/ICMP/callback/API closure is not established.

## Evidence and replay

Exact argv, strict raw goal identities, all7CSV fields/multiplicities, From, warnings, controls and helper/caller schedules are in results.json and raw outputs. No synthetic aggregate report.

From the snapshot CycloneTCP cwd, candidate1/setup.py --run BASELINE --out FRESH performs zero-goal diagnostics; candidate1/run_modes.py --run BASELINE --out FRESH --phase assess|controls|final executes fixed stages. native1/native_replay.py uses the same --run/--out interface. Wrap with full_share_freeze_outputs.py, explicitly capture Why3/config/net_config.h and all read baseline/AST/raw roots via --input-root. Read-only final-tools/read_results.py --prefix FRESH_PREFIX --out FRESH [--baseline FRESH_BASELINE] [--expected ORIGINAL_RESULTS] compares exact normalized commands/complete identities and6field CSV identity/multiplicity while recording genuine seventh-field status variance. Finalizer is one-shot historical publication.

## Limitations

- Candidate/local revisions are proposals only. Shared immutable publication and project-wide consumer invalidation are missing infrastructure owned by root; private copying is not shared reuse.
- Every complete export must have exit0, nonempty JSON, exact announced count, unique goal/behavior and four-field identity, boolean passed iff Valid. Missing/zero/timeout schedules are not closure. Initial assessment is distinct from fresh final modes.
- Ownership/deallocation, returned-local initialization, loop preservation, Typed pointer/union and From model gaps remain exact raw obligations. Whole API is not certified by conditional green schedules.
- Typed reports Allocation, initialization and danglingness not yet implemented for \freeable/\allocable, plus Undefined array-size for flexible ChunkDesc[]. These warnings affect the scoped ownership predicates and helper calls even when all selected primary goals are Valid. Alignment/function-pointer RTE guards are skipped; original libc free receives generated missing exits/termination clauses. No deallocation/ownership certificate follows from62/62.
- Negative controls are effective only for first intended source-bound alarm; false-post Eva additionally requires nonbottom own target exit. Unknown/earlier-alarm/pruned controls remain ineffective, even if a different check fails. Named false WP is separate.
- False-post Eva for osFreeMem/memPoolFree first reaches NULL input; Queue first reaches non-INCOMPLETE partial entry; Neighbor first reaches readonly all-PERMANENT table. Their reachability does not establish active ownership-domain consistency or successful deallocation. Native zero-chunk allocation cases supply only finite captured-ABI domain observations.
- Source/executable tokens and native full-flag preprocessing/token/prefix/extraction checked independently. Native original and candidate contracts erase identically; finite frames do not prove abstract padding/initialization properties.
- The initial read-only consumption checker did not recognize Frama weak-prototype layout for osFreeMem. Failed capture preserved; fresh checker accepts only exact named adjacent weak prototype before definition and compares full effective spec to modular declaration.
- Current batch captures baseline command/native recipes and consumed parsed outputs explicitly from setup onward. Older Create historical recipe/AST capture omissions remain unchanged in its separate provenance supplement.
- Native driver inherited two stale description fragments: Ethernet exclusions and IPv6 global-constant prefix. This fixture has only an ICMP abort boundary, and selects4 source prefixes without an ipv6.c definition unit; actual plan, link and reconstructed prefix/body evidence determine its scope.
- Baseline automatic runner diagnostic may select Bytes; no Bytes acceptance. Substantive schedules Typed, all installed models unchanged.

Captured policy31 and feature15 tests passed. No new confirmed production defect. Next eligible source preparation: ndpUpdateNeighborCache, subject to fresh dedup; packet-send scope remains separate.
