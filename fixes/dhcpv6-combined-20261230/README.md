# DHCPv6 follow-up repair integration

Five source-reviewed repairs are applied to three production files (six functions):

- IA_NA, Advertise and Reply advance from the option actually returned by the scanner. Top-level cursors use `size_t`.
- No-RTOS RelayStop clears the running flag after socket cleanup.
- Non-Ethernet DUID generation obtains EUI-64 through `context->interface`.
- Status logging bounds its message reads by the validated payload extent.

[The combined patch](implementation.patch) is guarded by [before/after source hashes](source-hashes.json). All six C/H guards match. Public function-interface templates are unchanged; their three catalog source bindings have been refreshed. The approved-baseline materializer includes the pinned patch. This authorizes the source delta, not a proof.

Validation: 31 policy tests and 15 feature tests pass. Importer-catalog and full production-token checks pass. The source gate now excludes only top-level `fixes/` snapshots, consistently with the production inventory; three real-Git regression tests and 18 existing gate tests pass. Real production changes, including nested `core/fixes/` paths, are still rejected when unauthorized. The original incorrectly invoked unittest command is retained as a harness failure; corrected discovery passed. Combined native regressions are complete: Relay 145,495 checks, IA_NA 197,171 checks, Advertise/Reply 2,002 ordinary checks plus all four two-level direct/ProcessMessage witnesses, DUID 107,527 checks per three profiles, and Status 784 cases / 9,409 output/frame checks. Coordinator validation checked 186 commands, 114 body rows, 19 positive observations and 28 separate controls/known failures, and rehashed all 1,699 delivered files. Whole-TU status-log format failure, callback lifetime and RTOS limits remain explicit. Final Eva→WP and independent WP on the changed functions and affected callers remain pending.

[Revalidation inventory](revalidation.json) marks 62 queue entries for investigation, conservatively including changed translation units and transitive lexical consumers. Previous stages/review flags and the original queue are preserved. This reference scan is not a complete resolved callback graph.

External coordinator evidence: `/home/moy/framac-proof-evidence/dhcpv6-combined-integration-20261230/coordinator`. The five per-finding records retain historical evidence and explicit callback, profile, logging and helper-closure limitations. Reviewed/accepted/certified remain false.
