# Repaired DHCPv6 ORO logger

Self-reviewed local investigation; reviewed, accepted and certified remain false. Full callback-sensitive API proof remains unresolved. The repaired byte traversal is exercised without the historical one-element-array restriction. No production code was changed.

## Exact exported schedules

| Selection | Valid/exported |
| --- | --- |
| proof-01/independent-dhcpv6DumpOroOption | 60/78 |
| proof-01/scheduler-helper | 2/2 |
| proof-01/endian-helper | 2/2 |
| proof-01/array-logger | 7/16 |
| proof-01/ordinary-options | incomplete {"wall_timeout": 120} |
| proof-01/proofOddSparse | 7/9 |
| proof-01/proofOddReadonly | 7/9 |
| proof-01/proofZeroSparse | 6/9 |
| proof-01/proofZeroReadonly | 6/9 |
| proof-01/proofOne | 2/9 |
| proof-01/proofOneReadonly | 2/9 |
| proof-01/proofOptionsZero | 0/4 |
| proof-01/proofOptionsOne | 0/4 |
| proof-01/proofOptionsOdd | 0/4 |
| proof-01/proofMany | 2/9 |
| proof-01/proofOptionsMany | 0/4 |
| proof-01/network-length-oracle | 3/3 |
| proof-01/cached-count-oracle | 1/1 |
| proof-01/byte-load-oracle | 9/11 |
| proof-01/false-post-dhcpv6DumpOroOption | 0/1 |
| proof-01/missing-Oro | 19/42 |
| proof-01/admitted-options-level | 0/2 |
| proof-01/combined-proofOddSparse | 1/2 |
| proof-01/combined-proofZeroSparse | 0/2 |
| proof-01/combined-proofMany | 0/2 |

## Native observations

- native-corrected-01/original: checks=1183348 odd_rejections=32768 code_matrix=65728 zero_matrix=8 callback_cases=7 readonly=3 stdio_errors=1 multi_cases=6 second_mutation=1 target_entries=98522 suspends=164547 resumes=164547 swap16=230028.
- native-corrected-01/candidate: checks=1183348 odd_rejections=32768 code_matrix=65728 zero_matrix=8 callback_cases=7 readonly=3 stdio_errors=1 multi_cases=6 second_mutation=1 target_entries=98522 suspends=164547 resumes=164547 swap16=230028.

## Scope and limitations

- Primary broad candidate retains all wire lengths, with no inherited requestedOption[1] or <=2 scope restriction. Repaired implementation uses a const byte pointer and actual LOAD16BE. No executable/model/config change in this investigation.
- Odd-length rejection reads initialized length only and returns ERROR_INVALID_OPTION before payload/prefix/logging. Option code and arbitrary level remain unused. Even zero requires prefix level<8 but no payload initialization; positive even requires level<7 and entry-readable/initialized payload bytes.
- Entry payload initialization is conservative: a real first logging callback can initialize bytes before the target reads them. Such a finite native observation is outside this candidate domain. Entry validity does not establish lifetime or preservation across callbacks; admitted header-free and second-item-free controls expose this candidate-domain hole, not rejected preconditions.
- The target caches n=wireLength/2 before logging. Later length changes do not change its loop count; later payload changes affect unread byte pairs. Code and label are cached before each item log. Last-use frees may be safe for this direct target while the actual dispatcher subsequently rereads live length. No dispatcher lifetime theorem is transferred.
- Conditional termination and no abnormal exits are asserted only on odd-length rejection. Even-branch logging termination/effects remain unbounded; normal NO_ERROR postconditions are conditional on normal return. A narrowed error theorem is not substituted for the full API.
- Actual no-RTOS suspend/resume and endian bodies are independently selected. Only exact local no-op contracts are added to no-RTOS C/H/private boundaries. Original endian/header clauses remain unchanged. No completed diagnostic is silently used as a successful provider.
- Frama-C generated variadic stdio contracts, external stream/frame/string assumptions and default termination/exits clauses remain explicit. Finite Eva green values/Extern/Considered-valid properties are not verification of real arbitrary callbacks or libc.
- Packed/flexible payload layout, pointer casts, returned/local initialization and implicit Typed hypotheses remain unresolved where indicated. LOAD16BE byte promotion arithmetic is checked separately; an open arithmetic goal is not itself a C overflow finding.
- Original/candidate source tokens and native preprocessing bytes match. Native/private full preprocessing bytes differ because private declarations/type context are added; separate string/comment-aware selected-body comparisons retain those raw differences and check exact target/helper bodies and extracted-versus-whole definitions. This does not establish Frama variadic transformation equivalence. Direct native units retain exact original preamble, optionLabel/prefix initializers and complete target definition in source order. Closing the feature guard is the only extraction scaffolding. Whole-TU and actual dispatcher are separately preserved.
- Captured DEBUG/IPv6/no-RTOS profile uses native size_t wider than unsigned int while PRIuSIZE expands to u. Original whole-TU/dispatcher/native-caller strict errors and Frama inserted size_t-to-unsigned casts remain unsuppressed. Ordinary formal dispatcher attempts are translated-call diagnostics. Failed whole-TU builds supply no native caller execution or callback coverage.
- Combined saved-Eva selections export only residual termination/exits checks here, not a new complete target/caller safety schedule or independent full-target certificate. Ordinary dispatcher entry contracts remain weak and recursive/helper effects open; finite fixtures supply specific initialized packets only. Dead/unreachable rows are preserved separately.
- Native target/helper entry counters are instrumentation-only observations; no function result or backend is replaced. Both views use actual libc streams, errors, cookie callbacks and real allocation. Allocation failure would stop the fixture. Positive exact output/frame checks are finite, not proof of portable effective type, arbitrary allocation or network reachability.
- The initial metadata native-control list placed header-free before second-free, while the pinned driver actually schedules second-free then header-free. Names/scenarios are identical and actual argv order is preserved and validated; no controls were rerun/reordered. Preexecution source review found a two-count native swap oracle error. No native program ran against that oracle. Active formal capture closed unchanged, the reserved native-01 guard stopped the original orchestrator before launch, and a fresh native-only copy corrected230030 to230028. The original assets/plan and hold/failure history remain immutable.
- False-post/control nonclosure, missing reports, translation failures and resource timeouts are distinct. A sanitizer fault is attributed to its first actual source/frame and width/region; load start and reported invalid address are separate. Missing width/geometry is not invented.
- Automatic diagnostic baseline has no SDK fingerprint. Each separate setup/proof/native phase captures751 installed-share files and32376 SDK/toolchain/native headers from start, with before/after/current checks. This is not a full host/Python-module freeze.
- The repaired ORO array-traversal finding is reconciled with fixes/dhcp-runtime-boundaries-20261228. Arbitrary logging ownership/lifetime needs a separate design; this candidate does not promise it or claim external reachability. Existing profile format findings are retained, not repaired here.

## Controls

- native-corrected-01/null: excluded-domain diagnostic.
- native-corrected-01/short: excluded-domain diagnostic.
- native-corrected-01/payload: excluded-domain diagnostic.
- native-corrected-01/header-level: excluded-domain diagnostic.
- native-corrected-01/item-level: excluded-domain diagnostic.
- native-corrected-01/wide: excluded-domain diagnostic.
- native-corrected-01/header-free: actual admitted-entry callback-lifetime diagnostic.
- native-corrected-01/second-free: actual admitted-entry callback-lifetime diagnostic.

## Replay

Fresh baseline: run_baseline.py --assets --out, diagnostic15-second limits. launch.py parse/all/native --assets --candidate --out supplies full SDK wrapping. Candidate run_oro.py uses explicit --run/--assets/--out and runs finite Eva before independent/modular/combined WP; run_native.py uses the same explicit baseline profile. All substantive attempts retain120-second wall/one-second prover/one analyzer and prover job. The native-corrected assets change only the preexecution counter oracle; their native run remains separate from the formal candidate.

Read-only validate_replay.py accepts --baseline, --assets, repeated --phase and fresh --out. It checks captures, actual ordered argv, nonempty successful JSON schedules with unique two/four-field identities and boolean verdicts, complete seven-column CSV continuations, source-bound native output/controls and skipped callers. Solver variance is allowed; it does not rerun analysis/tests. Actual Frama-C argv and saved Eva states remain available for CLI or GUI replay in fresh outputs.

First31 policy and15 feature tests ran after all substantive freezes. Prior local seals and the captured repaired source were rehashed. Native/From/context observations remain separate from independent proof and arbitrary callback/library assumptions.
