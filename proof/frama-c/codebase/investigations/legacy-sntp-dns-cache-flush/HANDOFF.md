# DNS cache Flush handoff

**Investigated; reviewed=false, accepted=false, certified=false.** Annotation/tooling only. Production executable code, helper contracts, public header, models and enabled features are unchanged. No aggregate certificate.

Target: `dns/dns_cache.c:dnsFlushCache:1`. Functional cache cleanup, frame/dependency, memory and ordinary caller scope only.

## Scope and actual ordering

Flush caches interface->netContext before scanning all cache states. NONE entries avoid owner/port/refCount reads. Non-NONE entries compare their owner pointer; only matching owners reach Delete. Permanent and referenced matching entries are deleted too. Delete conditionally unregisters IN_PROGRESS/nonzero-port entries, then clears state/refCount without freeing or clearing the whole borrowed slot. Unregister rereads interface->netContext, scans all registrations and clears every matching callback pointer without invoking callback functions. Cached context and helper rereads remain distinct; no arbitrary overlap/lifetime preservation is inferred.

The C-only candidate requires initialized readable netContext, all cache states, and owner fields guarded by state!=NONE. Its no_match behavior has a no-write frame; matching effects and additional safety requirements remain open. No whole-context initialization, padding initialization, arbitrary separation or no-match writability is added. The original public header is unchanged; ordinary caller requirements remain independently checked.

The single approved refinement adds one loop block: bounds, local initialization and cached-local-context invariants; four no_match-only preservation invariants and a no_match-only loop frame; and a counter variant. It changes no function/helper contract, requirement, behavior or executable token. Matching loop effects remain unbounded. All establishment/preservation/frame/variant/RTE obligations are retained separately; the invariants are not accepted initialization bridges. Initial and refined batches remain distinct.

## Exact WP schedules

| Phase / stage | Passed / exported | RTE passed / exported | Process / announced |
|---|---:|---:|---|
| pilot/independent-flush | 21/43 | 7/16 | rc 0; 43 |
| pilot/selected-no-match | 6/8 | 0/0 | rc 0; 8 |
| pilot/helper-dnsDeleteEntry | 36/36 | 11/11 | rc 0; 36 |
| pilot/helper-udpUnregisterRxCallback | 61/64 | 21/23 | rc 0; 64 |
| pilot/helper-udpRegisterRxCallback | 70/71 | 21/22 | rc 0; 71 |
| pilot/false-post | 0/1 | 0/0 | rc 0; 1 |
| pilot/missing-state | 6/8 | 0/0 | rc 0; 8 |
| pilot/missing-interface | 6/8 | 0/0 | rc 0; 8 |
| pilot/fixture-callers | 16/46 | 13/16 | rc 0; 46 |
| pilot/general-flush | 11/33 | 5/16 | rc 0; 33 |
| pilot/affected-caller-requirements | 0/6 | 0/0 | rc 0; 6 |
| pilot/ordinary-caller | No nonempty JSON | — | timeout 90 s; 71 |
| pilot/target-helper-independent | No nonempty JSON | — | timeout 90 s; 143 |
| formal/independent-flush | 50/62 | 15/17 | rc 0; 62 |
| formal/selected-no-match | 18/18 | 0/0 | rc 0; 18 |
| formal/loop-flow | 16/16 | 0/0 | rc 0; 16 |
| formal/helper-dnsDeleteEntry | 36/36 | 11/11 | rc 0; 36 |
| formal/helper-udpUnregisterRxCallback | 62/64 | 21/23 | rc 0; 64 |
| formal/helper-udpRegisterRxCallback | 70/71 | 21/22 | rc 0; 71 |
| formal/false-post | 0/1 | 0/0 | rc 0; 1 |
| formal/missing-state | 17/18 | 0/0 | rc 0; 18 |
| formal/missing-interface | 17/18 | 0/0 | rc 0; 18 |
| formal/fixture-callers | 16/46 | 13/16 | rc 0; 46 |
| formal/general-flush | 11/33 | 5/16 | rc 0; 33 |
| formal/affected-caller-requirements | 0/6 | 0/0 | rc 0; 6 |
| formal/ordinary-caller | No nonempty JSON | — | timeout 90 s; 71 |
| formal/target-helper-independent | 147/162 | 47/51 | rc 0; 162 |

Completed means rc0/no timeout and exact nonempty scheduled JSON with unique goal/behavior plus function/property identities and strict boolean passed iff verdict valid. Missing/failed/empty exports remain incomplete. Selected schedules may omit global RTE; loop-flow selects invariant/variant properties only. Actual overlaps are recorded, not summed. The target-helper stage is independent multi-function WP, not a saved-Eva proof. Fresh helper scopes remain modular and conditional on open callees.

Actual ordinary caller cuts:

- pilot/affected-caller-requirements: dnsFlushCache 0/6, dnsDeleteEntry 0/0, udpUnregisterRxCallback 0/0. Zero named cuts are not closure.
- formal/affected-caller-requirements: dnsFlushCache 0/6, dnsDeleteEntry 0/0, udpUnregisterRxCallback 0/0. Zero named cuts are not closure.

## Finite Eva / From

| Phase / context | Valid target From | Valid helper From | Target frame | Nonvalid / Dead rows | Process / CSV |
|---|---:|---:|---:|---:|---|
| pilot/eva-original-flushEmpty | 0 | 0 | 0 | 0 / 98 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-original-flushOther | 0 | 0 | 0 | 0 / 93 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-original-flushNullOwners | 0 | 0 | 0 | 0 / 93 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-original-flushPassive | 0 | 2 | 0 | 0 / 73 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-original-flushActiveZero | 0 | 2 | 0 | 0 / 71 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-original-flushActiveMissing | 0 | 5 | 0 | 0 / 32 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-original-flushActiveDuplicates | 0 | 5 | 0 | 5 / 22 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-original-flushNull | 0 | 0 | 0 | 3 / 106 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-original-flushNullContext | 0 | 0 | 0 | 1 / 102 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-original-flushSparseState | 0 | 0 | 0 | 1 / 99 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-original-flushSparseInterface | 0 | 0 | 0 | 3 / 94 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-nomatch-flushEmpty | 0 | 0 | 1 | 0 / 104 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-nomatch-flushOther | 0 | 0 | 1 | 0 / 99 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-nomatch-flushNullOwners | 0 | 0 | 1 | 0 / 99 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-nomatch-flushPassive | 0 | 2 | 0 | 0 / 79 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-nomatch-flushActiveDuplicates | 0 | 5 | 0 | 5 / 28 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-false-post-flushEmpty | 0 | 0 | 1 | 1 / 105 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-missing-state-flushSparseState | 0 | 0 | 1 | 3 / 104 | {'returncode': 0, 'schedules': []} / present |
| pilot/eva-missing-interface-flushSparseInterface | 0 | 0 | 1 | 3 / 99 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-original-flushEmpty | 0 | 0 | 0 | 0 / 98 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-original-flushOther | 0 | 0 | 0 | 0 / 93 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-original-flushNullOwners | 0 | 0 | 0 | 0 / 93 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-original-flushPassive | 0 | 2 | 0 | 0 / 73 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-original-flushActiveZero | 0 | 2 | 0 | 0 / 71 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-original-flushActiveMissing | 0 | 5 | 0 | 0 / 32 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-original-flushActiveDuplicates | 0 | 5 | 0 | 5 / 22 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-original-flushNull | 0 | 0 | 0 | 3 / 106 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-original-flushNullContext | 0 | 0 | 0 | 1 / 102 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-original-flushSparseState | 0 | 0 | 0 | 1 / 99 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-original-flushSparseInterface | 0 | 0 | 0 | 3 / 94 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-nomatch-flushEmpty | 0 | 0 | 1 | 0 / 104 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-nomatch-flushOther | 0 | 0 | 1 | 0 / 99 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-nomatch-flushNullOwners | 0 | 0 | 1 | 0 / 99 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-nomatch-flushPassive | 0 | 2 | 0 | 0 / 79 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-nomatch-flushActiveDuplicates | 0 | 5 | 0 | 5 / 28 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-false-post-flushEmpty | 0 | 0 | 1 | 1 / 105 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-missing-state-flushSparseState | 0 | 0 | 1 | 6 / 104 | {'returncode': 0, 'schedules': []} / present |
| formal/eva-missing-interface-flushSparseInterface | 0 | 0 | 1 | 5 / 99 | {'returncode': 0, 'schedules': []} / present |

These are finite surviving paths. Matching-helper Dead rows on no-match contexts are not positive helper evidence. Unknown/Invalid/Dead/pruned/library-specification fallback paths remain nonpositive. Valid frame observations do not establish whole-function/caller closure; no target From clauses are invented for assigns nothing. Missing-initialization controls retain Invalid initialization and Unknown guards/invariant-establishment outcomes; selected zero-RTE control results can be insensitive. Full seven-column properties, literal recognized continuation newlines and duplicate rows are preserved.

## Native behavior and controls

Native execution is tied to initial candidate01, separately from refined formal annotations. Both original and initial candidate complete plain/sanitized runs:

- original: EMPTY=4, OTHER=10, PASSIVE=32, ACTIVE=24, MIXED=16, READONLY=1, UNREGISTER=33.
- nomatch: EMPTY=4, OTHER=10, PASSIVE=32, ACTIVE=24, MIXED=16, READONLY=1, UNREGISTER=33.

The matrix checks empty poison patterns, distinct/NULL nonmatching owners, every position of passive permanent/referenced matching entries, active zero-port/missing/duplicate registrations, mixed tables and hardware read-only no-match storage. Whole-context byte comparisons allow only the expected state/refCount/callback writes. Sparse initialization is assessed separately by Eva; native poison is not an uninitialized-value theorem. Unknown enum value99 is a captured compiler/C case, not a portable enum-range theorem.

All helpers are actual Flush/Delete/UDP Register/Unregister bodies. A single unregister observer delegates unchanged arguments, return and writes; no network provider is replaced. The harness registers its own abort-only user callback as an opaque token, not a rebound production callback. It is never invoked by these helper bodies; the direct callback control verifies its abort. Same-translation-unit Delete calls are not misreported as wrapper observations. No native netProcessLinkChange execution is claimed.

Five controls per view abort with exact categories: NULL-interface UBSan member access; NULL-context UBSan member access; ASan heap-buffer-overflow READ4 at the first state access from a one-byte allocation (reported wild pointer); read-only matching slot ASan SEGV WRITE in real Delete; direct abort-only user callback. Controls1–3 violate basic storage requirements. Read-only matching control4 can satisfy the minimal global requirements but lies outside the no-match guarantee and needs additional writable storage. Control5 bypasses Flush. No production defect or external reachability claim follows. Raw addresses/stacks/categories and actual delegate symbols are pinned in native-audit.json. Strict builds use no warning exceptions.

Final native preprocessing is byte-identical to initial executable preprocessing, but no refined native run or transfer of counts into formal proof totals is claimed.

## Provenance and replay

The fresh baseline is a15s diagnostic attempt with generated-context Eva, not a certificate. Initial approval preceded the fixed pilot/native sequence; the second exact source-map approval preceded the sole refined batch. All initial evidence, initial native evidence and approved maps remain immutable. No subsequent refinement or substantive limit increase.

Full captures include all751 installed share files/eight resolved executables, project/dependency/header/config/task/generated-view inputs and path inventories. Native GCC-M consumed headers are captured before execution and rechecked afterward; this is not exhaustive SDK/loaded-library/plugin/compiler-subprogram capture. Actual baseline argv has two omitted strategy units and no callee-contracts.c argument. Actual helper source/declared contracts and historical worker annotation differences are retained. Typed unsupported aligned/valid_function guards and standard libc/model assumptions remain explicit.

The read-only validator uses explicit phase paths, exact argv/goal/source/model/tool/header identities and genuine solver/export variance qualification. For portability, only complete quoted include-path lines in generated baseline headers are root-normalized, while their raw hashes and all other header bytes/hashes remain recorded. Why3 path assignments are separately resolved/root-normalized with exact provider-file hashes; all other config bytes remain pinned. Tests/history/seal are separate. From an equivalent CycloneTCP root:

```sh
python3 ../tmp/dns-cache-flush/baseline-assets/verify_parallel_model_freeze_v3.py --out proof/frama-c/codebase/out-UNIQUE-baseline-all-models -- python3 ../tmp/dns-cache-flush/baseline-assets/run_baseline.py --out proof/frama-c/codebase/out-UNIQUE-baseline
python3 ../tmp/dns-cache-flush/candidate01-assets/replay.py --run proof/frama-c/codebase/out-UNIQUE-baseline --out proof/frama-c/codebase/out-UNIQUE-pilot --assets ../tmp/dns-cache-flush/candidate01-assets
python3 ../tmp/dns-cache-flush/native01-assets/replay_native.py --run proof/frama-c/codebase/out-UNIQUE-baseline --formal proof/frama-c/codebase/out-UNIQUE-pilot --out proof/frama-c/codebase/out-UNIQUE-native --assets ../tmp/dns-cache-flush/native01-assets
python3 ../tmp/dns-cache-flush/candidate02-assets/replay.py --run proof/frama-c/codebase/out-UNIQUE-baseline --out proof/frama-c/codebase/out-UNIQUE-formal --assets ../tmp/dns-cache-flush/candidate02-assets
python3 ../tmp/dns-cache-flush/validate.py --baseline proof/frama-c/codebase/out-UNIQUE-baseline --phase pilot=proof/frama-c/codebase/out-UNIQUE-pilot --phase formal=proof/frama-c/codebase/out-UNIQUE-formal --native proof/frama-c/codebase/out-UNIQUE-native --native-view-phase pilot --out proof/frama-c/codebase/out-UNIQUE-validation
```

Detailed final scope: `tmp/dns-cache-flush/FINAL_SCOPE.md`.
Result SHA256: `62d3435283b8d60cb12c6e705fa98ac966dc46b3a386c5ce887c7c64afb1f79b`.
Patch SHA256: `5727fb78aa1c1564c9594095f66a70c01451231c8f7f9ae7751e7b4e3ae8a16d`.
Validator SHA256: `d61e93c40956b3f6c774ed1fa9888fb44c4416432cefac705fac9a0036a0e6d3`.
Assets: 87; reports: 21; input manifests: 5; raw files: 884.
Verified 58089 prior addressable hashes and 8135 current inputs after tests. All earlier evidence/cachefiles unchanged.

Policy31/31 and feature15/15 passed after all freezes ended. Reviewed/accepted/certified=false. Coordinator alone integrates or assigns another lease.
