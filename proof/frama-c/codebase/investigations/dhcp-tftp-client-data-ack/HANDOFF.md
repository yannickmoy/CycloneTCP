# TFTP DATA/ACK send investigation

The selected functions are `tftpClientSendDataPacket` and `tftpClientSendAckPacket` in the captured `tftp/tftp_client_misc.c`. This is a source-bound, unreviewed investigation. Neither target is accepted or certified. Original executable bodies and feature settings are preserved.

## Exact scope and source order

Both functions immediately form their packed header in the context, read the current block, and write an outgoing length before calling the real `socketSendTo`. They sample the actual volatile clock and reset the retry count after any normally returned socket error. DATA computes `sizeof(TftpDataPacket)+outDataLen` with actual `size_t` wrapping; ACK writes four and does not read `outDataLen` or state. The candidate requires only the reached input fields, four writable header bytes and three writable metadata fields. It intentionally retains large DATA lengths on the NULL-socket helper error path, where no payload is read. It does not impose a downstream 512-byte capacity restriction on those defined error inputs.

The `absent_socket` behavior proposes returned error, modulo length, typed and byte header values, initialization, frames and dependencies. The active-socket behavior has unfinished backend, alias, lifetime and frame obligations; invalid non-NULL socket pointers are admitted by the proposed target entry clauses and fail actual-body controls. These are candidate-domain holes, not successful rejected-precondition tests. The NULL-socket scope is not the whole API.

The actual helper initializes a non-NULL `written` output before testing `socket`. NULL socket leaves destination, data, length and lock pointers unused. The finite non-NULL tests use a valid `Socket` and `NetContext` with the actual unsupported socket type, observing its real error and object frames. TCP/UDP/raw transport implementations in the native link are named abort-only exclusions; none fabricates success or normal-return preservation. The formal views keep actual selected helper bodies and explicitly unresolved external bodies.

## Dependencies and reusable contracts

The package resolves seven interfaces from source-matched definition/header views, strips those interfaces from disposable original-body views, imports the concrete sidecar, and compares the effective parsed interfaces. `swapInt16` is copied from the canonical existing template and rerun independently. The mutex and volatile clock candidates remain source/profile/model-qualified. The behavior-selected `socketSendTo` export contains only assigns and ensures for its two NULL-socket behaviors: no RTE/default termination goals are exported despite the common RTE flag. It is a property partition, not helper memory/termination closure or an active-socket theorem. Typed union warnings remain visible, including warnings from original global IP/message initializer models.

The first assessment's finite From run cannot validate the inherited `*written \from \nothing` clause's indirect dependencies. The single executed helper-only refinement changes that dependency to `indirect:written`; actual pointer-selection/guard effects motivate the change. Fresh final Eva marks both reached NULL-socket `absent_count` From clauses Valid. Both target contracts and every executable body remain unchanged. The final independent and Eva→WP passes consume the same seven final imported interfaces. No new input restriction, initialization bridge or volatile-clock equality premise is introduced. Root canonical integration and invalidation of other consumers are pending; lane-private publication is not project-wide reuse.

## Ordinary callers and finite native scope

Actual `WriteFile`, `ReadFile` and `FlushFile` bodies are retained. The bounded Write fixture fills one block, wraps the block number and buffers success despite an ignored send return; Read emits the ACK using the old block before incrementing it; Flush emits a final DATA packet, then reaches real `ProcessEvents` and the real NULL-socket receive error. These constructed NULL-socket states do not establish connected-session reachability or automatically demonstrate a new public API bug. The prior OpenFile repair is separate and remains source-bound to its own evidence.

Native positive tests compare the original and annotation views separately: 262,258 checks per view. Every 16-bit block value is exercised with coupled lengths, rather than a Cartesian product of all lengths; separate DATA size boundaries include `SIZE_MAX`. Sparse ACK input, actual unsupported-socket error frames and the three public caller contexts are checked. The public observations and source order establish finite caller outputs; individual ignored send returns are not separately instrumented. Native execution occurred once before the From-only revision; all 32 full measured native preprocessed outputs and the fixture/backend/profile bytes are identical for the final view. Single-thread clock observations are finite checks, not a general clock theorem. Candidate-only storage/invalid-pointer controls are classified separately from deliberately false return/capacity/nonwrapping oracles. The short-allocation controls cross a 619-byte allocation with a two-byte write starting at offset 618 and separately reported invalid address at offset 619; they also violate later metadata storage, so they do not isolate one requirement. Fault attribution binds the first reported frame to the actual compiled source statement/hash; reported invalid addresses and access starts remain distinct.

The measured profile leaves `TFTP_TRACE_LEVEL` undefined (effective zero in its preprocessor guards), enables TCP/UDP/raw sockets and uses the actual no-RTOS implementation. No production feature was suppressed.

## Preserved preparation failures and evidence limits

The automatic baseline's two 15-second timeouts are diagnostics and have no SDK fingerprint. Every separate setup/import/proof/native phase uses the full runtime wrapper: Frama-C/Why3/Qed/plugins, Opam, compiler and Python trees, transitive runtime libraries, all 751 installed share inputs and 32,376 SDK files. This is the declared captured scope, not a whole-host guarantee.

The first setup preserves multiple-assertions-per-comment rejection and an undefined trace-constant guard; fresh fixture copies only split comments and include `debug.h`. All original/candidate bodies and target clauses remain identical. The initial importer parse commands both succeed, but its strict interface reader rejects changed typedef/cast spellings; a successor comparison requires identical parsed scalar typedefs and complete struct definitions and normalizes only the witnessed pointer/sizeof spellings and exact redundant address grouping. It does not erase arbitrary expression parentheses. Every failed attempt remains nonpositive. A later lexical consumer reader failed on an unrelated non-UTF8 source comment; its unchanged-input failed record is retained. A fresh reader uses lossless Latin-1 byte mapping and physical LF line indexing. The resulting definition/call-site census is a lexical superset, not a complete semantic call graph or canonical integration.

Complete nonempty JSON schedules alone supply goal counts; timeout, error, empty and missing exports remain diagnostics. Four-field identity, unique goal/behavior keys, boolean passed/Valid agreement, actual argv and full seven-field CSV continuations are checked. Finite From properties, unrelated Dead rows, conditional modular successes and independent body results remain distinct. All review/acceptance/certification flags remain false.

## Recorded final outcomes

- `tftpClientSendDataPacket`: independent 30/51 exported goals Valid.
- `tftpClientSendAckPacket`: independent 29/49 exported goals Valid.

Final context schedules:

- `proofDataZero-combined`: 7/7.
- `proofDataWrap-combined`: 7/7.
- `proofAck-combined`: 7/7.
- `proofUnsupported-combined`: 30/41.
- `proofPublicWrite-combined`: 7/9.
- `proofPublicRead-combined`: 7/9.
- `proofPublicFlush-combined`: 7/9.
- `proofSocketNull-combined`: 95/95.

Raw counts and controls are in the result and read-only validator, including all incomplete attempts and model warnings. From occurrences by phase: `{"assess-eva": {"Unknown": 1, "Valid": 39}, "assess-wp": {"Unknown": 1, "Valid": 39}, "final-eva": {"Valid": 40}, "final-wp": {"Valid": 40}, "native": {}}`. They are not independent coverage counts. First tests in this package:31 policy +15 feature, both passing.

Paths: reusable runners `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/CycloneTCP/proof/frama-c/specs/runners/packages/tftp-client-data-ack`; contract templates `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/CycloneTCP/proof/frama-c/specs/contracts/packages/tftp-client-data-ack`; final evidence `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/tftp-client-data-ack`; validator `/home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/CycloneTCP/proof/frama-c/specs/runners/packages/tftp-client-data-ack/validate_final.py`. All commands, dependencies, exact snapshots and reports are hash-bound.
