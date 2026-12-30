# Repaired ipAllocBuffer handoff

Matched annotation-only candidate for IP own-header overflow rejection, result/frame/dependencies and conditional termination/no-exit; remaining success readability/initialization proposals remain conditional on open runtime/helper cuts. No full allocation theorem.

Reviewed, accepted and certified are false. Sources/models/helpers are unchanged. No substantive refinement was executed.

Result: `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-ip-allocation-repaired.json` SHA256 `38203df530433730d49a919176322e9ea7a75f7cec11521dec8fe76016611bbd`.
Annotation patch: `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/candidate-ip-allocation-repaired.patch` SHA256 `14a7908af0ec6a148abff3a677541e3e69c387fa0f567a4ab8206c432649f61d`.
Detailed scope and replay: `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/ip-allocation-repaired/final01-tools/SCOPE.md`.

| Schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| formal/independent-ip | True | 17 / 20 | 5 / 8 |
| formal/general-ip | True | 7 / 10 | 5 / 8 |
| formal/selected-overflow | True | 8 / 8 | 0 / 0 |
| formal/selected-termination | True | 1 / 1 | 0 / 0 |
| formal/selected-exits | True | 1 / 1 | 0 / 0 |
| formal/selected-remaining-posts | True | 2 / 2 | 0 / 0 |
| formal/false-post | True | 3 / 4 | 0 / 0 |
| formal/missing-guard | True | 4 / 8 | 0 / 0 |
| formal/helper-ethAllocBuffer | True | 10 / 12 | 8 / 10 |
| formal/helper-netBufferAlloc | True | 22 / 35 | 17 / 25 |
| formal/helper-netBufferSetLength | True | 110 / 127 | 62 / 73 |
| formal/helper-netBufferFree | True | 9 / 11 | 0 / 0 |
| formal/helper-netBufferGetLength | True | 24 / 24 | 9 / 9 |
| formal/helper-memPoolAlloc | True | 4 / 6 | 1 / 2 |
| formal/helper-memPoolFree | True | 3 / 4 | 0 / 0 |
| formal/helper-osAllocMem | True | 2 / 3 | 0 / 1 |
| formal/helper-osFreeMem | True | 2 / 3 | 0 / 0 |
| formal/actual-caller-udpAllocBuffer | True | 5 / 7 | 3 / 5 |
| formal/fixture-overflow-callers | True | 9 / 10 | 0 / 0 |
| formal/fixture-remaining-callers | True | 15 / 39 | 4 / 8 |
| combined/ipOverflowNull-target | True | 2 / 2 | 0 / 0 |
| combined/ipOverflowNull-caller | True | 2 / 2 | 0 / 0 |
| combined/ipUninitialized-target | True | 9 / 9 | 0 / 0 |
| combined/ipUninitialized-caller | True | 0 / 3 | 0 / 0 |

Schedules overlap; these counts cannot be added into a certificate. Missing/failed/empty exports remain nonpositive. Finite From/frame contexts include Dead/Unknown/pruned/control rows separately:

| Context | Kind | Status counts |
|---|---|---|
| formal/eva-scoped-ipOverflowNull | assigns clause | {"Valid": 1} |
| formal/eva-scoped-ipOverflowNull | from clause | {"Valid": 1} |
| formal/eva-scoped-ipOverflowReadonly | assigns clause | {"Valid": 1} |
| formal/eva-scoped-ipOverflowReadonly | from clause | {"Valid": 1} |
| formal/eva-scoped-ipOverflowLowerBoundary | assigns clause | {"Valid": 1} |
| formal/eva-scoped-ipOverflowLowerBoundary | from clause | {"Valid": 1} |
| formal/eva-false-ipOverflowNull | assigns clause | {"Valid": 1} |
| formal/eva-false-ipOverflowNull | from clause | {"Valid": 1} |
| formal/eva-missing_guard-ipUninitialized | assigns clause | {"Unknown": 1} |
| formal/eva-missing_guard-ipUninitialized | from clause | {"Unknown": 1} |

Native original/scoped and plain/sanitized evidence uses real allocation bodies with only osAllocMem/osFreeMem delegating observers; no successful providers. Direct UDP invokes actual IP, but finite observations are not general caller closure. Stdout OFFSET denotes UDP total overhead; actual IP offsets are74/50/52/48. Resource failures and invalid-storage controls have the exact scope recorded in the audit.

Captured policy31 and feature15 tests passed. Sealed186assets/4588raw/12input manifests/25reports; rehashed4816prior UDP artifacts.

Limitations:
- Own-overflow scope only has no offset entry requirement in measured ETH profile; the full target retains open allocation/result/offset runtime obligations. Selected post success does not discharge those cuts.
- The candidate is not a general safe-input characterization: successful allocation with invalid offset storage remains possible in its unrestricted ETH remaining domain. Native NULL/undersized/readonly/freed controls are not excluded by an unconditional candidate entry requirement.
- No-link candidate requires writable offset for unconditional writes, including own-overflow/failure. Alternate formal profiles remain blocked by existing annotations; native evidence is separate.
- Actual helper contracts and bodies remain unchanged, with allocation/SetLength/free and caller proof gaps. Standard libc, Typed pointer initialization/padding/provenance and ownership remain model/domain boundaries.
- Combined fresh-source Eva-to-WP checks are finite contexts, separate from independent WP; no serialized-state load/save or historical result transfer.
- Native actual-M captures exact optimized/sanitized compilation paths before execution, not an exhaustive SDK/runtime/toolchain-subprogram capture. Resource failure counts are environment-specific.
- Native stdout OFFSET is the total UDP overhead marker (82/58/60/56), not IP offset. Actual IP finite checks use74/50/52/48 respectively.
- No new production/model fixes or substantive annotation refinement were executed. Draft corrections and exact lineage are preserved; all results remain unreviewed/unaccepted/uncertified.

Portable drivers accept explicit baseline/output/assets paths. Emit fresh plans before execution, then supply those exact plans and the source/config expectations to the read-only validator. No saved state is loaded.

- Formal `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/ip-allocation-repaired/formal01-assets/replay.py` with `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/ip-allocation-repaired/formal01-assets/schedule.json`.
- Actual-build headers `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/ip-allocation-repaired/header02-tools/capture_headers.py`; native `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/ip-allocation-repaired/native01-tools/replay_native.py` using native01-assets and candidate02-assets.
- Combined `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/ip-allocation-repaired/combined01-assets/replay_combined.py`.
- Read-only validator `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/ip-allocation-repaired/final01-tools/validate.py`, expectations `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/ip-allocation-repaired/final01-tools/expectations.json`; result variance reported, never substituted.

Next is repaired dnsCompareEncodedName; udpInvokeRxCallback source preparation is reserved after it.
