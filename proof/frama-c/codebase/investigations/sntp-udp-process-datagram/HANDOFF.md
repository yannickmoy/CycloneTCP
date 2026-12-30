# UDP receive-prefix handoff

C-only reached-field metadata requirements, modular short_datagram INVALID_HEADER and empty_descriptor FAILURE result/frame/dependency proposals. Measured IPv4+IPv6/trace-off/MIB-disabled/noRTOS profile. General packet/socket/callback/queue memory and caller scope remains open.

Reviewed, accepted and certified are false. Bodies/helpers/public headers/models remain unchanged. No substantive refinement was made.

Result `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/result-udp-process-datagram.json` SHA256 `23272770423fc15bde5d9415045911fbaeedd761b1e0b1d19b97e0ab8a16ca1a`.
Annotation patch `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/candidate-udp-process-datagram.patch` SHA256 `d8f34ca456ce3af3fcd05af3773e17d14e54e3400c8a6b40ebd7cc39fb7e971f`.
Detailed scope/replay `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-process-datagram/final01-tools/SCOPE.md`.

| Schedule | Completed | Valid / goals | RTE valid / goals |
|---|---:|---:|---:|
| pilot/wp-target-full | False | 0 / 0 | 0 / 0 |
| pilot/wp-original-full | False | 0 / 0 | 0 / 0 |
| pilot/wp-short | True | 132 / 132 | 0 / 0 |
| pilot/wp-empty | False | 0 / 0 | 0 / 0 |
| pilot/wp-posts | False | 0 / 0 | 0 / 0 |
| pilot/wp-frames | False | 0 / 0 | 0 / 0 |
| pilot/wp-false-posts | False | 0 / 0 | 0 / 0 |
| pilot/wp-missing-length-init | False | 0 / 0 | 0 / 0 |
| pilot/wp-helper-netBufferGetLength | True | 24 / 24 | 9 / 9 |
| pilot/wp-helper-netBufferAt | True | 25 / 39 | 13 / 19 |
| pilot/wp-helper-swapInt16 | True | 2 / 2 | 0 / 0 |
| pilot/wp-helper-ipCalcChecksum | False | 0 / 0 | 0 / 0 |
| pilot/wp-helper-ipCalcChecksumEx | True | 52 / 72 | 27 / 34 |
| pilot/wp-helper-ipCalcUpperLayerChecksumEx | True | 21 / 24 | 3 / 3 |
| pilot/wp-helper-ipv4IsBroadcastAddr | True | 41 / 41 | 22 / 22 |
| pilot/wp-helper-ipCompAddr | True | 31 / 35 | 19 / 19 |
| pilot/wp-helper-socketMulticastFilter | True | 72 / 72 | 28 / 28 |
| pilot/wp-helper-udpInvokeRxCallback | True | 16 / 36 | 14 / 34 |
| pilot/wp-helper-udpUpdateEvents | True | 24 / 37 | 22 / 35 |
| pilot/wp-helper-osSetEvent | True | 0 / 1 | 0 / 1 |
| pilot/wp-helper-netBufferAlloc | True | 22 / 35 | 17 / 25 |
| pilot/wp-helper-netBufferCopy | False | 0 / 0 | 0 / 0 |
| pilot/wp-helper-netBufferFree | True | 9 / 11 | 0 / 0 |
| pilot/wp-caller-ipv4ProcessDatagram | True | 36 / 70 | 18 / 43 |
| pilot/wp-caller-requirements-ipv4ProcessDatagram | True | 16 / 25 | 0 / 0 |
| pilot/wp-caller-ipv6ProcessPacket | False | 0 / 0 | 0 / 0 |
| pilot/wp-caller-requirements-ipv6ProcessPacket | True | 2 / 26 | 0 / 0 |
| pilot/wp-early-fixtures | False | 0 / 0 | 0 / 0 |
| pilot/wp-header-fixtures | False | 0 / 0 | 0 / 0 |
| pilot/wp-dispatch-fixtures | False | 0 / 0 | 0 / 0 |
| combined/emptyShort-target | True | 3 / 4 | 0 / 0 |
| combined/emptyShort-caller | False | 0 / 0 | 0 / 0 |
| combined/sparseShort-target | False | 0 / 0 | 0 / 0 |
| combined/sparseShort-caller | True | 0 / 2 | 0 / 0 |
| combined/emptyAtWrap-target | True | 3 / 4 | 0 / 0 |
| combined/emptyAtWrap-caller | False | 0 / 0 | 0 / 0 |

Schedules overlap and cannot be summed. Missing/failed/empty exports remain nonpositive. Independent/combined/native are distinct scopes. Finite From/frame counts below include inactive behaviors and pruned or Unknown contexts; see result finite_context_qualification and exact audit rows before interpreting them.

| Finite context | Kind | Status counts |
|---|---|---|
| pilot/eva-scoped-emptyShort | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-emptyShort | from clause | {"Unknown": 2} |
| pilot/eva-scoped-sparseShort | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-sparseShort | from clause | {"Unknown": 1} |
| pilot/eva-scoped-wrappedShort | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-wrappedShort | from clause | {"Unknown": 2} |
| pilot/eva-scoped-emptyBeyond | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-emptyBeyond | from clause | {"Unknown": 2} |
| pilot/eva-scoped-emptyAtWrap | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-emptyAtWrap | from clause | {"Dead": 2} |
| pilot/eva-scoped-sparseSplit | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-sparseSplit | from clause | {"Dead": 1} |
| pilot/eva-scoped-badEncodedLow | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-badEncodedLow | from clause | {"Unknown": 1} |
| pilot/eva-scoped-badEncodedHigh | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-badEncodedHigh | from clause | {"Unknown": 1} |
| pilot/eva-scoped-zeroIpv6Checksum | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-zeroIpv6Checksum | from clause | {"Unknown": 1} |
| pilot/eva-scoped-noSocketNoCallback | assigns clause | {"Valid": 1} |
| pilot/eva-scoped-noSocketNoCallback | from clause | {"Unknown": 1} |
| pilot/eva-scoped-actualCallback | assigns clause | {"Unknown": 1} |
| pilot/eva-scoped-actualCallback | from clause | {"Unknown": 1} |
| pilot/eva-scoped-missingLengthInit | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-missingLengthInit | from clause | {"Dead": 2} |
| pilot/eva-scoped-missingContextInit | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-missingContextInit | from clause | {"Dead": 2} |
| pilot/eva-scoped-nullInterface | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-nullInterface | from clause | {"Dead": 2} |
| pilot/eva-scoped-nullAncillary | assigns clause | {"Dead": 1} |
| pilot/eva-scoped-nullAncillary | from clause | {"Dead": 1} |
| pilot/eva-false-emptyShort | assigns clause | {"Valid": 1} |
| pilot/eva-false-emptyShort | from clause | {"Unknown": 2} |
| pilot/eva-missing_length_init-missingLengthInit | assigns clause | {"Dead": 1} |
| pilot/eva-missing_length_init-missingLengthInit | from clause | {"Dead": 1} |
| combined/emptyShort-target | assigns clause | {"Valid": 1} |
| combined/emptyShort-target | from clause | {"Unknown": 2} |
| combined/emptyShort-caller | assigns clause | {"Valid": 1} |
| combined/emptyShort-caller | from clause | {"Unknown": 2} |
| combined/sparseShort-target | assigns clause | {"Valid": 1} |
| combined/sparseShort-target | from clause | {"Unknown": 1} |
| combined/sparseShort-caller | assigns clause | {"Valid": 1} |
| combined/sparseShort-caller | from clause | {"Unknown": 1} |
| combined/emptyAtWrap-target | assigns clause | {"Dead": 1} |
| combined/emptyAtWrap-target | from clause | {"Dead": 2} |
| combined/emptyAtWrap-caller | assigns clause | {"Dead": 1} |
| combined/emptyAtWrap-caller | from clause | {"Dead": 2} |

Native: four positive processes each MATRIX1875/SPARSE11/CALLBACK1/QUEUES8/FULL1/READONLY1/CHECKSUM2;16 negative processes and two plain32MiB resource children. Exact observed resource counts and first-fault geometry are in the audit. Actual callback/queue/event/heap/checksum bodies are finite evidence, not universal provider/lifetime closure. Captured policy31/feature15 passed.

Sealed 655 assets / 1766 raw files / 17 input manifests / 20 reports. Rehashed 12977 prior artifacts.

Limitations:
- C-only guarded metadata/short/empty behavior proposal; public H and all actual helper contracts unchanged. Later socket/callback/queue effects and safe-input requirements remain open. No separation or whole-context/unused-storage initialization bridge.
- Selected behavior/post/frame schedules overlap and cannot close full runtime obligations. Exact nonempty completed reports only; missing/failed/empty reports and unsupported checks remain nonpositive.
- Existing GetLength whole-descriptor validity and At address/size/payload/addition preconditions are helper cuts, not target-domain requirements. EmptyAtWrap is an actual source early return pruned by an existing helper contract, not source nontermination.
- Native measured trace/MIB-disabled/noRTOS profile uses real checksum/queue/buffer/event bodies and exact-type application callback; general callback, ownership, allocation, lifetime, union/packed-pointer and ordinary caller proofs remain open.
- Finite actual-body Eva/From and source-based combined contexts remain separate from independent WP. A selected false post needs its own concrete target exit and named alarm; earlier helper pruning is retained.
- Global terminates false/exits true gives no termination/no-exit theorem. No prior helper certificate, source/model/provider repair or saved-state reuse.
- Actual native consumed headers are40 exact GCC-M sets before/after, not exhaustive SDK/runtime capture. Functional Internet checksum does not imply network delivery or authenticity.
- Full target and IPv6 caller timeouts/noJSON do not supply a complete inventory; completed IPv4 and selected caller schedules retain their actual open obligations. Selected short/empty/post/frame results are overlapping property selections; all actual full/helper/caller runtime outcomes remain explicit.
- Real normal-return result-set proposal remains unproved where translation/model/timeout gaps occur. Existing blanket helper requirements can prune source-defined empty/sparse rejection paths.
- No substantive refinement was made; public H, helper C/H/loops and executable bodies remain byte-stable. Broad native success does not close sparse or universal helper/callback/ownership domains.
- First reported sanitizer fault is not a proof of earliest language-level undefined behavior. Exact compiler/ABI coordinates and no-width UBSan diagnostics remain distinct.
- Outer formal orchestration capture does not independently enumerate broad JSON registries; the inner formal capture includes all consumed registry/config inputs. Snapshot-ready ancestry is baseline-bound, not consumed formal input.
- Failed self-review01 was an orchestration-stage classification error before substantive execution, corrected under fresh review02; no proof/native result was rewritten.
- Historical UDP saved-state diagnostic overwrite remains explicitly qualified in its immutable prior handoff. No saved states are reused in this batch.
- No new confirmed production defect or source/model repair. Existing allocation arithmetic repair remains source-bound; existing helper annotations are not accepted providers.

Portable replay:
- Independent formal `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-process-datagram/formal01-assets/replay.py` with its own schedule/assets and fresh diagnostic baseline.
- Actual-build headers `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-process-datagram/native01-tools/capture_headers.py` and native `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-process-datagram/native01-tools/replay_native.py` use pilot views/native01-assets and exact object-specific warning policy.
- Separate fresh-source combined `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-process-datagram/combined01-assets/replay_combined.py` uses pilot views; no saved states.
- Explicit phase/plan/capture validator `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-process-datagram/final01-tools/validate.py`, expectations `/home/moy/framac_parallel_repaired_20261228_082231/worker-sntp/tmp/udp-process-datagram/final01-tools/expectations.json`; actual invocation/argv in PUBLICATION_PLAN.json.

Next eligible preparation: udpSendBuffer, then udpSendDatagram, subject to current queue deduplication. No earlier helper proof is inherited.
