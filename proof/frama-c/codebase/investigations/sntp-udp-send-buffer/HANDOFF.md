# UDP send-prefix handoff

C-only four count/length metadata requirements, modular oversized INVALID_LENGTH and empty_descriptor FAILURE result/frame/dependency proposals. Measured IPv4+IPv6/trace-off/MIB-disabled/noRTOS profile. General header/address/context alias, source-selection/checksum/backend memory and ordinary caller scope remains open.

Reviewed, accepted and certified are false. Bodies/helpers/public headers/models remain unchanged. No substantive refinement was made.

Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-udp-send-buffer.json` SHA256 `e0282aefdaeab8eaaa325fae65ca5166387dff6b8157e8edfbe568ae8cd819d5`.
Annotation patch `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/candidate-udp-send-buffer.patch` SHA256 `f20f0225ae6f9b617098f3bff4dfbc60cd40bb29892b9228c047b97986ddd21b`.
Detailed scope/replay `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-send-buffer/final01-tools/SCOPE.md`.

| Schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| pilot/wp-target-full | False | 0 / 0 | 0 / 0 |
| pilot/wp-original-full | False | 0 / 0 | 0 / 0 |
| pilot/wp-oversized | True | 79 / 79 | 0 / 0 |
| pilot/wp-empty | False | 0 / 0 | 0 / 0 |
| pilot/wp-posts | True | 1 / 2 | 0 / 0 |
| pilot/wp-frames | False | 0 / 0 | 0 / 0 |
| pilot/wp-false-posts | True | 1 / 3 | 0 / 0 |
| pilot/wp-missing-length-init | False | 0 / 0 | 0 / 0 |
| pilot/wp-helper-netBufferGetLength | True | 24 / 24 | 9 / 9 |
| pilot/wp-helper-netBufferAt | True | 25 / 39 | 13 / 19 |
| pilot/wp-helper-swapInt16 | True | 2 / 2 | 0 / 0 |
| pilot/wp-helper-swapInt32 | True | 2 / 2 | 0 / 0 |
| pilot/wp-helper-ipCalcChecksum | False | 0 / 0 | 0 / 0 |
| pilot/wp-helper-ipCalcChecksumEx | True | 52 / 72 | 27 / 34 |
| pilot/wp-helper-ipCalcUpperLayerChecksumEx | True | 21 / 24 | 3 / 3 |
| pilot/wp-helper-ipv4SelectSourceAddr | True | 165 / 165 | 115 / 115 |
| pilot/wp-helper-ipv6SelectSourceAddr | False | 0 / 0 | 0 / 0 |
| pilot/wp-helper-netGetDefaultInterface | True | 14 / 14 | 11 / 11 |
| pilot/wp-helper-ipSendDatagram | True | 5 / 9 | 3 / 7 |
| pilot/wp-helper-netBufferAlloc | True | 22 / 35 | 17 / 25 |
| pilot/wp-helper-netBufferAppend | True | 40 / 40 | 15 / 15 |
| pilot/wp-helper-netBufferFree | True | 9 / 11 | 0 / 0 |
| pilot/wp-caller-udpSendDatagram | False | 0 / 0 | 0 / 0 |
| pilot/wp-caller-requirements-udpSendDatagram | False | 0 / 0 | 0 / 0 |
| pilot/wp-early-fixtures | False | 0 / 0 | 0 / 0 |
| pilot/wp-header-fixture | False | 0 / 0 | 0 / 0 |
| pilot/wp-source-fixtures | False | 0 / 0 | 0 / 0 |
| combined/oversizedEmpty-target | True | 3 / 4 | 0 / 0 |
| combined/oversizedEmpty-caller | False | 0 / 0 | 0 / 0 |
| combined/oversizedSparse-target | False | 0 / 0 | 0 / 0 |
| combined/oversizedSparse-caller | True | 0 / 2 | 0 / 0 |
| combined/emptyAtWrap-target | True | 3 / 4 | 0 / 0 |
| combined/emptyAtWrap-caller | False | 0 / 0 | 0 / 0 |

Schedules overlap and cannot be summed. Missing/failed/empty exports remain nonpositive. Independent/combined/native are distinct scopes. Finite From/frame counts below include inactive behaviors and pruned or Unknown contexts; see result finite_context_qualification and exact audit rows before interpreting them.

| Finite context | Kind | Status counts |
|---|---|---|
| pilot/eva-scoped-oversizedEmpty | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-oversizedEmpty | from clause | {"Unknown": 2} |
| pilot/eva-scoped-oversizedSparse | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-oversizedSparse | from clause | {"Unknown": 1} |
| pilot/eva-scoped-emptyHeader | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-emptyHeader | from clause | {"Unknown": 2} |
| pilot/eva-scoped-emptyAtWrap | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-emptyAtWrap | from clause | {"Dead": 2} |
| pilot/eva-scoped-splitHeader | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-splitHeader | from clause | {"Dead": 1} |
| pilot/eva-scoped-invalidFamily | assigns clause | {"Unknown": 1} |
| pilot/eva-scoped-invalidFamily | from clause | {"Unknown": 1} |
| pilot/eva-scoped-noIpv4Address | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-noIpv4Address | from clause | {"Dead": 1} |
| pilot/eva-scoped-noIpv6Address | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-noIpv6Address | from clause | {"Dead": 1} |
| pilot/eva-scoped-downIpv4Link | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-downIpv4Link | from clause | {"Dead": 1} |
| pilot/eva-scoped-downIpv6Link | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-downIpv6Link | from clause | {"Dead": 1} |
| pilot/eva-scoped-missingLengthInit | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-missingLengthInit | from clause | {"Dead": 2} |
| pilot/eva-scoped-nullBuffer | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-nullBuffer | from clause | {"Dead": 2} |
| pilot/eva-scoped-nullDestination | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-nullDestination | from clause | {"Dead": 1} |
| pilot/eva-false-oversizedEmpty | assigns clause | {"Valid": 1} |
| pilot/eva-false-oversizedEmpty | from clause | {"Unknown": 2} |
| pilot/eva-missing_length_init-missingLengthInit | assigns clause | {"Dead": 1} |
| pilot/eva-missing_length_init-missingLengthInit | from clause | {"Dead": 1} |
| combined/oversizedEmpty-target | assigns clause | {"Valid": 1} |
| combined/oversizedEmpty-target | from clause | {"Unknown": 2} |
| combined/oversizedEmpty-caller | assigns clause | {"Valid": 1} |
| combined/oversizedEmpty-caller | from clause | {"Unknown": 2} |
| combined/oversizedSparse-target | assigns clause | {"Valid": 1} |
| combined/oversizedSparse-target | from clause | {"Unknown": 1} |
| combined/oversizedSparse-caller | assigns clause | {"Valid": 1} |
| combined/oversizedSparse-caller | from clause | {"Unknown": 1} |
| combined/emptyAtWrap-target | assigns clause | {"Dead": 1} |
| combined/emptyAtWrap-target | from clause | {"Dead": 2} |
| combined/emptyAtWrap-caller | assigns clause | {"Dead": 1} |
| combined/emptyAtWrap-caller | from clause | {"Dead": 2} |

Native: four positive processes each EMPTY1030/LONG47/FORMATS3591/SPARSE5/READONLY1;16 memory/assertion controls,4 direct lower-send binding aborts and36 reached prefix-boundary aborts. Exact first-fault source/geometry and pseudo-header/checksum assertions are in the audit. Actual source-selection/default-interface/checksum/IP prefix evidence ends at exact-type abort-only IPv4/IPv6 send exclusions; no target network return/delivery theorem. Captured policy31/feature15 passed.

Sealed 852 assets / 2093 raw files / 18 input manifests / 19 reports. Rehashed 14894 prior artifacts.

Limitations:
- C-only four guarded count/length metadata requirements and modular oversized/empty behavior proposal. Public H/helpers/loops unchanged; later memory/alias/backend effects remain open, no whole-object initialization or separation bridge.
- Selected behavior/post/frame schedules overlap and cannot close full runtime obligations. Exact nonempty completed reports only; missing/failed/empty reports and unsupported checks remain nonpositive.
- Existing GetLength whole-descriptor validity and At address/size/payload/addition preconditions are helper cuts. Source selectors/default-interface and checksum assumptions remain explicit; sparse native early exits do not discharge them.
- Native exact-type abort-only lowerIPv4/IPv6 send wrappers preserve actual formatting/selector/checksum/IP-dispatch prefix. No successful provider or target network return/delivery theorem; general alias/lifetime and ordinary udpSendDatagram caller remain open.
- Finite actual-body Eva/From and fresh source-based combined contexts remain separate from independent WP. A selected false post needs its own concrete target exit and named alarm; earlier helper pruning is retained.
- Global terminates false/exits true gives no termination/no-exit theorem. No prior helper certificate, source/model/provider repair or saved-state reuse.
- Actual native consumed headers are48 exact GCC-M sets before/after, not exhaustive SDK/runtime capture. Functional Internet checksum does not imply network delivery or authenticity.
- Preparation01 fixture requested totals exceeded16-bit chunk fields; unexecuted substantive plans preserved. Corrected preparation02 uses two real chunks, unchanged contracts and source bodies.
- Full target/helper/caller missing/failed exports do not supply a complete inventory. Selected oversized/empty/post/frame results overlap; no aggregate certificate.
- No substantive refinement. Public H/helper C/H/loops and executable bodies remain byte-stable. Early native outcomes do not close sparse or universal helper/alias/lifetime/backend domains.
- Initial setup01 fixture truncation and wrong requested-total oracle were found before substantive execution. Corrected candidate02 contexts/native02 fixture use actual16-bit two-chunk totals. Initial successful preparation and unexecuted plans remain preserved.
- First reported sanitizer fault is not a proof of earliest language-level undefined behavior. Exact compiler/ABI coordinates and no-width UBSan/SEGV diagnostics remain distinct.
- Historical UDP saved-state diagnostic overwrite remains explicitly qualified in its immutable prior handoff. No saved states are reused in this batch.
- No new confirmed production defect or source/model repair. Existing allocation arithmetic repair remains source-bound; existing helper annotations are not accepted providers.

Portable replay:
- Independent formal `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-send-buffer/formal02-assets/replay.py` with its own schedule/assets and fresh diagnostic baseline.
- Actual-build headers `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-send-buffer/native02-tools/capture_headers.py` and native `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-send-buffer/native02-tools/replay_native.py` use pilot views/native02-assets with no warning exceptions; exact-type abort-only lowerIPv4/IPv6 wrappers have direct controls.
- Separate fresh-source combined `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-send-buffer/combined01-assets/replay_combined.py` uses pilot views; no saved states.
- Explicit phase/plan/capture validator `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-send-buffer/final01-tools/validate.py`, expectations `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-send-buffer/final01-tools/expectations.json`; actual invocation/argv in PUBLICATION_PLAN.json.

Next eligible preparation: udpSendDatagram, then udpReceiveDatagram, subject to current queue/lease deduplication. No earlier helper proof is inherited.
