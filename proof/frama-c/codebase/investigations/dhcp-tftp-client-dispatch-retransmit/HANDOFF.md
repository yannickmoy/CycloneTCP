# TFTP ProcessPacket / RetransmitPacket — qualified unresolved handoff

Both targets remain unaccepted; reviewed/accepted/certified are false. Original executable bodies are unchanged.

- `tftpClientProcessPacket` independent: 100/123 exported Valid.
  - Finite target-containing `proofPacketUnsupported-combined`: 28/34 exported Valid.
  - Finite target-containing `proofPacketMismatch-combined`: 28/34 exported Valid.
  - Finite target-containing `proofPacketShort-combined`: 28/34 exported Valid.
  - Finite target-containing `proofPacketIgnored-combined`: 32/34 exported Valid.
  - Finite target-containing `proofPacketData-combined`: 38/46 exported Valid.
  - Finite target-containing `proofPacketAck-combined`: 38/46 exported Valid.
  - Finite target-containing `proofPacketError-combined`: 38/46 exported Valid.
- `tftpClientRetransmitPacket` independent: 49/73 exported Valid.
  - Finite target-containing `proofRetransmitRrq-combined`: 10/10 exported Valid.
  - Finite target-containing `proofRetransmitAck-combined`: 10/10 exported Valid.
  - Finite target-containing `proofRetransmitInvalid-combined`: 17/22 exported Valid.
  - Finite target-containing `proofDataRetry-combined`: 10/12 exported Valid.
  - Finite target-containing `proofEventsRetry-combined`: 441/448 exported Valid.

Independent new-guarantee obligations: {"tftpClientProcessPacket": {"valid": 33, "total": 36}, "tftpClientRetransmitPacket": {"valid": 0, "total": 12}}. Modular caller successes remain conditional on these clauses.

Final goal identities, remaining rows, exact seven-column CSVs, warnings and ordered commands: /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/tftp-client-dispatch-retransmit/validation-01.

Validation totals: {"phases": 5, "initial_support_only": true, "argv": 113, "complete_wp": 66, "incomplete_wp": 0, "completed_eva": 28, "failed_eva": 0, "csv_files": 94, "csv_rows": 349352}. Archive: {"prior_manifests": 57, "prior_files": 140463, "annotation_patch_applies_to_captured_baseline": true, "tests": [31, 15], "test_input_scope": "Contemporaneous maintained C/H/PY/PATCH/ACSL/template/config files in private CycloneTCP/Common/CycloneCRYPTO/CycloneSSL; before/after path sets and bytes equal. Raw out-* and caches excluded.", "closed_phase_triples": 9, "all_phase_argv": 233, "reviewed": false, "accepted": false, "certified": false}.

Native finite case/check counts: {"original": {"checks": 74619, "ip": 4439, "packet": 65546, "retransmit": 2308, "ordinary": 4}, "candidate": {"checks": 74619, "ip": 4439, "packet": 65546, "retransmit": 2308, "ordinary": 4}}. First fault/source/control classifications remain in the validator.

Final selected From statuses: {"Valid": 12}.

- One Packet refinement adds six explicit length-preservation/readability/initialization guarantees in matched short and ignored-opcode behaviors. Preconditions, helper clauses and executable statements are unchanged. The new ensures are independently checked obligations; modular caller results do not establish them. Native runtime remains the initial-view execution, with fresh final preprocessing/body identity only—not a new-contract validation theorem.
- Both selected functions are fresh primary investigations. Earlier supporting attempts remain historical; their counts or caller results do not close these direct bodies.
- Measured scope is LP64, dual IPv4/IPv6, actual no-RTOS helpers and TFTP_TRACE_LEVEL undefined (preprocessor trace-disabled). Native profile guards and both fresh setup macro exports bind these facts; no arbitrary RTOS, trace-enabled or ABI equivalence is inferred.
- The explicit main canonical-template reconciliation was recorded after initial candidate generation. Actual C/H and prior lane contracts were read beforehand; no retroactive pre-generation catalog lookup claim. Canonical source/templates match the private initial sources.
- ipCompAddr has guarded second-length and payload requirements. Unsupported first lengths permit an unused NULL second pointer; both-zero lengths compare TRUE. Its native observations and prefix proofs are distinct from unresolved IPv6/memcmp/union obligations.
- ProcessPacket compares source/server addresses before length/opcode. Candidate context-member storage is required even on unsupported-source returns for address formation; no NULL-context early exemption. Initialization follows reached fields. Recognized dispatch paths retain incomplete handler writable/storage/alias requirements and are not generally certified.
- Retransmit reads state and selected serverPort/serverTid, socket and outPacketLen. NULL-socket scope adds no payload/IP initialization or capacity bound. Absent field-preservation postconditions are separately counted obligations, not inherited helper guarantees.
- Initial assessment EventsRetry reaches missing UDP-send effects, then an unknown netUnlock precondition after the socket netContext reread. No successful backend, initialization, frame or clock bridge repairs this boundary.
- Actual ProcessData/Ack/Error and ProcessEvents caller bodies are retained. The candidate does not become an accepted provider because an ordinary finite caller or a modular caller succeeds. General dispatch through real socket receive and nonNULL send remain open.
- Both-view native positives are finite case/check groups, not counts of all function entries or input coverage. They include sparse/readonly storage, short headers across opcodes, actual state updates, invalid-socket return and NULL-socket errors. Candidate-only memory controls, false oracles and abort-only boundaries are separate.
- Readonly accepted DATA dispatch and an invalid pointed socket satisfy the broad candidates but fail actual native access checks: admitted unsafe domain holes, not rejected-precondition successes. Const-local modular controls do not establish sound writability exclusion.
- Abort-only UDP/TCP/raw/buffer/update backends supply no normal-return, packet delivery, progress, post-send frame or later retry/clock behavior. General network closure is outside the native theorem.
- Typed/Hoare union and library/model warnings, missing specifications, open call requirements, failed/empty/timed-out exports and Dead successors remain explicit. Installed models are unchanged. No independently checked proof certificate is claimed.
- The original15s automatic baseline has no SDK/full-runtime fingerprint. Subsequent separate phases have contemporaneous full source/profile/share/SDK/runtime captures; no retroactive baseline coverage.
- From rows apply only to the actual selected finite contexts. No whole-API dependency closure is inferred from a finite export.
- The revision audit historical unchanged_helpers key lists fourteen other interfaces: thirteen support interfaces plus the unchanged selected Retransmit target. It is an interface-identity set, not fourteen proved helper bodies.
- Lane-local sidecars/consumer manifests remain candidate revisions, not project-wide canonical adoption. Root owns integration and affected-consumer invalidation. The lexical consumer census is not a resolved whole-project reverse graph.

Portable fresh replay: /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/CycloneTCP/proof/frama-c/specs/runners/packages/tftp-client-dispatch-retransmit/README-v3.md. The explicit-phase validator performs no proof/native rerun and permits genuine solver variance.
