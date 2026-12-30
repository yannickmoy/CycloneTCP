# Repaired udpAllocBuffer handoff

Matched annotation-only candidate for own UDP-header overflow rejection without offset entry requirements; selected frame/return and conditional termination results separate from whole-function RTE and remaining success posts. See exact schedule/audit and SCOPE.md.

Reviewed, accepted and certified are all false. Production/model sources are unchanged. No new substantive refinement was made; the one native preparation correction adds exact build-flag header/CPP capture before any native program.

Source-bound result: `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-udp-allocation-repaired.json` (SHA256 `0553f745f2bca99da747b11058c4b39fdd6b9ece03f60e328d0800fbb547e095`).
Candidate annotation patch: `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/candidate-udp-allocation-repaired.patch` (SHA256 `cea73ec8348a5e937b2175e1edd6e09a1e28995d70e68a09afcf9cbdf7fd6d8e`).
Detailed scope: `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-allocation-repaired/final01-tools/SCOPE.md`.

Evidence limitation: failed combined01 overwrote two older normalized.c diagnostic outputs. Their original bytes are unavailable; old/new hashes and modified copies are preserved. Source/model/state/CSV/WP-report and actual native build inputs were unchanged, but native current broad-capture equality has an explicit two-file exception. Combined01 results are diagnostic-only; final combined02 reruns fresh Eva then WP from source without loading states.

Exact correction: `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-allocation-repaired/combined-output-rewrite-evidence/correction.json`.

| Schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| formal/independent-udp | True | 13 / 17 | 2 / 5 |
| formal/general-udp | True | 4 / 7 | 2 / 5 |
| formal/selected-overflow | True | 7 / 7 | 0 / 0 |
| formal/selected-termination | True | 1 / 1 | 0 / 0 |
| formal/selected-remaining-posts | True | 2 / 3 | 0 / 0 |
| formal/false-post | True | 3 / 5 | 0 / 0 |
| formal/missing-guard | True | 3 / 7 | 0 / 0 |
| formal/helper-ipAllocBuffer | True | 7 / 10 | 5 / 8 |
| formal/helper-ethAllocBuffer | True | 10 / 12 | 8 / 10 |
| formal/helper-netBufferAlloc | True | 22 / 35 | 17 / 25 |
| formal/helper-netBufferSetLength | True | 110 / 127 | 62 / 73 |
| formal/helper-netBufferFree | True | 9 / 11 | 0 / 0 |
| formal/helper-netBufferGetLength | True | 24 / 24 | 9 / 9 |
| formal/helper-memPoolAlloc | True | 4 / 6 | 1 / 2 |
| formal/helper-memPoolFree | True | 3 / 4 | 0 / 0 |
| formal/helper-osAllocMem | True | 2 / 3 | 0 / 1 |
| formal/helper-osFreeMem | True | 2 / 3 | 0 / 0 |
| formal/helper-mdnsDeleteMessage | True | 4 / 14 | 2 / 8 |
| formal/actual-caller-udpSendDatagram | False | 0 / 0 | 0 / 0 |
| formal/actual-caller-mdnsCreateMessage | True | 24 / 85 | 21 / 77 |
| formal/fixture-overflow-callers | True | 6 / 10 | 0 / 0 |
| formal/fixture-remaining-callers | False | 0 / 0 | 0 / 0 |
| combined/overflowNull-target | True | 2 / 2 | 0 / 0 |
| combined/overflowNull-caller | True | 1 / 2 | 0 / 0 |
| combined/uninitializedOffset-target | True | 8 / 8 | 0 / 0 |
| combined/uninitializedOffset-caller | True | 0 / 3 | 0 / 0 |

Finite From/frame rows below are per context, including separately named negative controls; Dead/Unknown rows and failed/pruned callers are nonpositive.

| Context | Property kind | Status counts |
|---|---|---|
| formal/eva-scoped-overflowNull | assigns clause | {"Valid": 1} |
| formal/eva-scoped-overflowNull | from clause | {"Valid": 1} |
| formal/eva-scoped-overflowReadonly | assigns clause | {"Valid": 1} |
| formal/eva-scoped-overflowReadonly | from clause | {"Valid": 1} |
| formal/eva-scoped-overflowLowerBoundary | assigns clause | {"Valid": 1} |
| formal/eva-scoped-overflowLowerBoundary | from clause | {"Valid": 1} |
| formal/eva-false-overflowNull | assigns clause | {"Valid": 1} |
| formal/eva-false-overflowNull | from clause | {"Valid": 1} |
| formal/eva-missing_guard-uninitializedOffset | assigns clause | {"Unknown": 1} |
| formal/eva-missing_guard-uninitializedOffset | from clause | {"Unknown": 1} |

These schedules overlap and must not be added into a certificate. Missing exports retain announced counts and raw diagnostics. Native original/scoped and plain/sanitized results are finite observations with actual osAllocMem/osFreeMem delegates; no ordinary network caller is executed.

Native profile outputs: `{"eth6": [[801, 188, 82, 13672], [801, 188, 82, 13672], [801, 188, 82, 13672], [801, 188, 82, 13672]], "eth4": [[801, 140, 58, 13672], [801, 140, 58, 13672], [801, 140, 58, 13672], [801, 140, 58, 13672]], "ppp6": [[801, 122, 60, 13672], [801, 122, 60, 13672], [801, 122, 60, 13672], [801, 122, 60, 13672]], "none6": [[534, 108, 56, 13672], [534, 108, 56, 13672], [534, 108, 56, 13672], [534, 108, 56, 13672]]}`.
Captured tests: policy31 and features15 passed. Available sealed evidence: 167 assets, 4646 raw files, 13 input manifests and 29 WP report files.

Portable entrypoints accept explicit baseline/output/assets paths. Emit each plan afresh before executing its one-shot driver.

- Formal: `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-allocation-repaired/formal01-assets/replay.py`; schedule `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-allocation-repaired/formal01-assets/schedule.json`.
- Actual-build header capture: `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-allocation-repaired/header02-tools/capture_headers.py` using native plan.
- Native: `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-allocation-repaired/native02-tools/replay_native.py` with fixture `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-allocation-repaired/native01-assets/native.c`.
- Separate combined: `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-allocation-repaired/combined02-assets/replay_combined.py` using fresh source-based Eva then WP in each invocation.
- Read-only validator: `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-allocation-repaired/final01-tools/validate.py`; explicit phase/plan paths, optional explicit path rewrite map for a fresh checkout. Solver-result variance is reported, not substituted.

The next reserved targets are repaired ipAllocBuffer and dnsCompareEncodedName. Their separate prepared assets/results are not part of this UDP theorem.
