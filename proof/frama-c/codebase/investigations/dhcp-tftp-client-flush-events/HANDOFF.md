# TFTP FlushFile / ProcessEvents — qualified unresolved handoff

Both targets remain unaccepted. Original executable bodies are unchanged; candidate annotations, finite fixtures and tooling are separated from external evidence. Worker self-review is complete; reviewed/accepted/certified are false.

- `tftpClientFlushFile` independent: 129/143 exported Valid; target-containing combined `proofFlushAckNull`: 74/77 exported Valid.
- `tftpClientProcessEvents` independent: incomplete (exit -9, timeout True); target-containing combined `proofEventsFuture`: 424/428 exported Valid.

Refinement: initial independent Flush 51/89 exported Valid; final 129/143 exported Valid. Six quiet postconditions, a guarded state invariant/frame and two guarded local-error invariants were added, with no new requires. Modular caller results rely on the candidate guarantees; full independent cut closure is reported separately.

Final quiet invariant/state/error/frame rows: 45/45 Valid in the independent model-qualified export. Remaining independent Flush properties: tftpClientFlushFile_assert_rte_initialization_4, tftpClientFlushFile_assert_rte_mem_access_3, tftpClientFlushFile_assert_rte_mem_access_5, tftpClientFlushFile_terminates, tftpClientProcessEvents_requires_length_write, tftpClientProcessEvents_requires_length_write_2, tftpClientProcessEvents_requires_socket_read, tftpClientProcessEvents_requires_socket_read_2, tftpClientSendDataPacket_requires_data_length_initialized, tftpClientSendDataPacket_requires_data_length_read, tftpClientSendDataPacket_requires_initialized_fields, tftpClientSendDataPacket_requires_metadata_storage, tftpClientSendDataPacket_requires_packet_storage, tftpClientSendDataPacket_requires_read_fields.

Fresh final selected From rows: {"Valid": 30}. First-refinement Complete/Rejected combined entries and their remaining termination cuts are retained separately in validation; neither a modular caller nor finite native run supplies missing body closure.

The full raw goal identities, unproved rows, seven-column CSVs, warnings and ordered commands are retained in /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/tmp/tftp-client-flush-events/validation-01.

Validation totals: {"phases": 7, "initial_support_only": true, "argv": 115, "complete_wp": 52, "incomplete_wp": 10, "completed_eva": 36, "failed_eva": 0, "csv_files": 88, "csv_rows": 323903}. Archive: 56 prior manifests / 135175 files unchanged; first 31 policy + 15 feature tests pass.

Native results: {"original": {"checks": 923666, "flush": 459007, "events": 257, "empty": 1024, "ordinary": 2}, "candidate": {"checks": 923666, "flush": 459007, "events": 257, "empty": 1024, "ordinary": 2}}. Controls and actual first-source attribution are in the validator. Normal returns and abort-only send prefixes are separate.

- Inherited helper candidates are not established as minimal domains. In particular SendDataPacket requires full writable packet storage even for header-only/NULL-socket paths. Those helper restrictions remain explicit open caller obligations; they were not copied into stronger target requirements to force closure.
- The consumer manifest is a lexical CycloneTCP-source superset, not a resolved whole-project reverse call graph. Common/Crypto/SSL external consumers and function-pointer aliases require coordinator integration review. The materialized catalog consumer text is a placeholder; the explicit consumer_manifest path in this result is authoritative.
- A final Eva postprocessing invocation passed an unsupported --tools flag and exited2 before producing child output. Its exact record is preserved. The unchanged reader then ran once with corrected argv; no proof/native attempt was repeated.
- Two Flush refinements change no preconditions: six quiet-state postconditions, a guarded state invariant/behavior-qualified frame, then two guarded local-error invariants. The final body proof must establish their cuts; no active transfer frame/progress or helper guarantee is assumed. Initial 51/89 remains separate. First refined pass rechecks all five modular Flush callers; the second changes no interface. Four final target-containing contexts include Complete, Rejected, ACK and EventsFuture.
- Native runtime was performed on the initial annotation view. Final setup compares actual preprocessing and executable tokens; reuse is limited to identical executable bodies, not proof postconditions or domain validation.
- Thirty initial selected From rows are Valid finite observations; no final From result is borrowed from that initial phase. Empty UDP Reset-to-Wait exercises the clear behavior only; Set behavior dependencies remain separately untested natively. Initial NULL Receive fixtures use a nonNULL count.
- Initial event helper exports21/21 while console25 includes two Terminating and two Unreachable categories. Inherited Hoare union warnings remain: no unconditional helper certificate.
- Both positive candidates retain incomplete active-path storage/initialization/alias/helper domains. An admitted malformed socket and readonly active Flush input are not rejected-precondition successes.
- Flush NULL/nonactive-state frame and conditional termination clauses are distinct from unrestricted active transfers. Events NULL socket clauses are distinct from active UDP/TCP/raw paths.
- Actual helper proofs remain contract/model-relative. The SocketReceiveFrom NULL-behavior Typed translation abort, general UDP/send attempts, inherited Hoare/Typed union warnings and weak/missing backend interfaces stay open. No helper-provider certificate is inferred.
- Original clock body and two independent volatile samples remain. Native empty-queue cases use a fixed observed fixture clock and exhausted retries/future states; send exclusions abort before the second retry sample and later timestamp/count writes.
- Native cases use actual no-RTOS/trace-disabled source and libc, finite fields and whole-byte frames. Excluded UDP send/update/buffer/TCP/raw backends abort; no successful providers or network-progress theorem.
- Actual WriteFile/ReadFile waiting fixtures are finite ordinary-caller evidence. Other consumers, including OpenFile, are source-identified but not revalidated here. No internal FlushFile production caller was found.
- The full initial false-post attempt is incomplete/nonpositive if it has no successful nonempty export; finite false error/frame assertions have separate scope. Const-local readonly fixtures are not a sound writability-exclusion test.
- The automatic 15-second baseline lacks SDK/full-runtime capture. All subsequent separate phases have their actual declared source/header/model/tool/SDK captures; no retroactive baseline claim.
- Lane-local templates are candidate revisions. Shared canonical adoption and consumer invalidation remain coordinator-owned. Source-bound evidence does not become a current certificate after external production repairs.

Replay from the intended CycloneTCP root using /home/moy/framac_parallel_repaired_20261228_082231/worker-dhcp/CycloneTCP/proof/frama-c/specs/runners/packages/tftp-client-flush-events/README-v3.md. Use fresh baseline/assets/output paths; the read-only validator accepts explicit phase/SDK/runtime paths and permits genuine solver variance. No proof/native rerun is performed by validation.
