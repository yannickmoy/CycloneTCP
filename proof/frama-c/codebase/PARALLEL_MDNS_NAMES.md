# Parallel mDNS name encoding and comparison

Both targets remain reviewed=false, accepted=false and certified=false. Six distinct narrow scopes are investigated: empty encoder, NULL-destination full-string measurement, sparse initial-dot failure, comparison NULL/recursion-limit return, idle position, and malformed first tag. These scopes are not one general contract or additive coverage. Exact fresh outcomes and worker differences follow below.

Encoding reads instance, service and domain in sequence; earlier helper failure can avoid later pointers. Failure may leave partial output, and a zero return does not imply no writes. No destination-capacity argument exists. Comparison rejects NULL components and excessive recursion before reads; otherwise domain[0] is read even for an idle position. One leading dot is skipped per recursive entry. Reserved/truncated tags and untouched header bytes remain guarded. Measurement deliberately excludes writing/alias paths and sparse later-NULL failures. Original DNS helper string/capacity/separation requirements are retained; no helper or loop annotations were dropped.

Worker independent counts were empty96/97(RTE26/27), measurement92/97(24/27), NULL/limit comparison135/135(80/80), DNS encoder79/83(37/37), parser59/72(24/30), endian4/4. Six90s timeouts have no JSON; general/helper-chain/caller scopes remain separate. Ordinary encoder cuts2/12 and comparison0/2 do not admit these restricted contracts as general APIs. No new loop invariants or deeper proof refinement was applied. False posts, missing-field controls and exact property/argv checks remain explicit.

Installed strncasecmp supplies a valid-nstring/frame model without case-folding/result semantics; modeled equality cannot establish the remaining string length. Native executes real C-locale libc; observed a/z=-25 is sign evidence, not an exact portable magnitude theorem. General pos+n wrap/object reasoning remains unresolved. Source aliases, future-component destination overwrite and partial-output cases are finite observations; successful overlaps outside the old helper separation contract do not prove that contract.

Default Eva recursion uses the written specification. The single unchanged-source unroll4 supplement still leaves both assertions Unknown. Its immutable producer wrongly records no cycle fallback because it misses a wrapped warning; the read-only audit preserves that raw false flag and records true fallback at depth4 with exact log/producer hashes and quoted warning. The compressed context has no recursive fallback but retains libc-result uncertainty. Neither is a general recursive-body proof, and a later singleton state after an Unknown assertion is not evidence that the assertion passed.

Qualified finite target/helper From counts are recomputed from strict raw property rows, excluding selected Unknown/Invalid contexts: encoder empty2/0, measurement0/0, sparse0/0, comparison early/idle4/0, malformed2/0, actual callers0/2. Dead and Considered-valid rows are retained but are not positive evidence. Full raw comparisons preserve multiline complete/disjoint-behavior properties in two WP reports.

Seven native views each execute1807 encoder calls,1051 comparisons,3 real format/duplicate callers,3 alias observations and5 exact partial-output cases, plus7 genuine sanitizer abort controls. All54 C/H token comparisons,36 formal whole-file preprocessing comparisons and35 native comparisons pass. Thirty-five native syntax builds pass;28 optimized production/helper builds remain strict, while7 deliberately sparse fixture builds retain maybe-uninitialized failures and demote only that diagnostic for execution. Earlier native01/native02 failures are archived; final counts are not added to them. Worker native preflight views are hash-equal to final formal views; fresh replay consumes its actual final formal output.

Three fresh phases capture sources/transitive headers, baseline/config/scripts/resolutions, native dependencies and751 installed-share files. Historical SNTP annotations remain unconsumed; dynamic runtime libraries/plugins are not exhaustively frozen. No production/model/provider changes. Main31policy+15feature tests are required before final recording. See [worker handoff](parallel-mdns-names/WORKER_HANDOFF.md), [coordinator audit](parallel-mdns-names/coordinator-review.json) and [machine record](parallel-mdns-names-results.json). Replay formal/native/recursion with the supplied F-baseline selection adapter, then the portable read-only audit and independent coordinator reviewer; seal.py remains worker-history-only.

Fresh coordinator verdict differences: measurement-only encoding is93/97 (worker92/97), whereas its real-helper chain is171/180 (worker172/180). The same named return-bound goal changes in opposite directions under these separate schedules. Exactly two corresponding seven-column postcondition rows change Unknown/Partially proven; their other six fields match. Stage statuses, warnings and every other property row match. No best-of aggregation or cause of solver variance is assumed. The raw comparison and SHA-bound property audit are preserved.

| Schedule | Coordinator result | Runtime checks Valid/total |
|---|---:|---:|
| formal/independent-encode-empty | 96/97 | 26/27 |
| formal/independent-encode-measure | 93/97 | 24/27 |
| formal/independent-encode-first-failure | No JSON; announced 97 | Unavailable |
| formal/independent-compare-early | 135/135 | 80/80 |
| formal/independent-compare-idle | No JSON; announced 136 | Unavailable |
| formal/independent-compare-malformed | No JSON; announced 139 | Unavailable |
| formal/helper-dns-encoder | 79/83 | 37/37 |
| formal/helper-dns-parser | 59/72 | 24/30 |
| formal/helper-endian | 4/4 | 0/0 |
| formal/false-encode-posts | 0/1 | 0/0 |
| formal/false-compare-posts | 0/1 | 0/0 |
| formal/fixture-encode-empty-encodeEmpty | 8/8 | 0/0 |
| formal/fixture-encode-measure-encodeMeasure | 3/9 | 0/0 |
| formal/fixture-compare-early-compareNull | 4/4 | 0/0 |
| formal/fixture-compare-idle-compareIdleDot | 5/5 | 0/0 |
| formal/fixture-compare-malformed-compareReserved | 6/8 | 0/0 |
| formal/general-encoder | No JSON; announced 59 | Unavailable |
| formal/general-comparison | No JSON; announced 131 | Unavailable |
| formal/measurement-real-helper-chain | 171/180 | 61/64 |
| formal/first-failure-real-helper-chain | No JSON; announced 180 | Unavailable |
| formal/affected-encoder-requirements | 2/15 | 0/0 |
| formal/affected-comparison-requirements | 4/10 | 0/0 |

Each encoding/comparison scope remains separate. Missing reports supply no certificate; recursion supplement Unknown assertions and specification fallback remain explicit.

Goal outcome differences: {"formal/independent-encode-measure": [{"behavior": null, "coordinator_passed": true, "goal": "typed_mdnsEncodeName_ensures", "worker_passed": false}], "formal/measurement-real-helper-chain": [{"behavior": null, "coordinator_passed": false, "goal": "typed_mdnsEncodeName_ensures", "worker_passed": true}]}

Stage status differences: {}

Warning differences: {}
