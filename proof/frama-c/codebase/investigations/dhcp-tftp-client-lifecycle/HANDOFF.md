# TFTP Init and CloseConnection — source-bound investigation

Both selected functions received fresh final independent WP and Eva→WP attempts using the same concrete imported contracts and original-body snapshot. Neither function is accepted as fully proved. Results remain unreviewed, unaccepted and uncertified.

| Final independent target | Valid / exported | Complete export |
|---|---:|---|
| tftpClientInit | 31 / 43 | True |
| tftpClientCloseConnection | 16 / 18 | True |

These exports do not establish full dependency closure. CloseConnection invokes the real socketClose body, whose multicast, TCP and receive-queue paths retain unresolved dependencies. The NULL-socket behavior is separate from open cleanup. No NULL-context support is invented.

Init retains the NULL error path and requires writable context storage only when nonNULL. The accessor candidate removes a requirement that the stored default pointer designate a writable network context; its real body only reads that pointer. No malloc-success, pointer validity or initialization bridge is supplied.

The original baseline used fixed 15-second diagnostics and both targets timed out. Its automatic SDK fingerprint is empty. The first setup driver failed Python syntax before any inner command; a fresh copy corrected one parenthesis. The library-entry Eva attempt was interrupted during synthetic global initialization; its zero completed command records are not a zero-goal success. The fresh finite-entry driver changes only the entry flag. These histories were preserved through the migration pause.

Reusable contracts now live in `proof/frama-c/specs/contracts/packages/tftp-client-lifecycle/*.acsl.in`; runners and fixtures live in `proof/frama-c/specs/runners/packages/tftp-client-lifecycle`. The resolver normalizes profile/macros and merged C/H clauses, strips exactly the five matched interfaces from original-body views, imports the concrete clauses, and verifies their effective consumption. Existing nonselected interfaces and all body annotations remain. The first materializer path typo and first literal typedef-comparison failure remain separate preparation failures. The corrected checker independently matches the two complete struct definitions used by sizeof. It changes no contract or body.

All seven final finite Eva contexts completed; Init and Deinit first encounter the unsupported logic-memset clause. Actual-body values and From rows are recorded separately. Final WP then reruns actual helpers, two independent targets, modular callers, false/missing controls and the seven saved contexts at the unchanged fixed budgets. Helper timeouts and model hypotheses remain open.

Native tests use both original and annotation-only bodies, actual no-RTOS locks, accessor, socketClose and ordinary Deinit/CloseFile consumers. They vary Init byte contents and stored default pointers, exercise NULL/readonly socket storage and empty UDP/raw/unused socket paths. Nonempty queue, multicast update and TCP abort terminate at explicit exclusion sentinels. Four candidate-only sanitizer controls distinguish two excluded storage inputs from two admitted unsafe downstream-pointer cases.

| Native view | Actual checks |
|---|---:|
| original | 789 |
| candidate | 789 |

The resumed native phase has its own complete source/SDK capture and precedes the final importer pass. It is not recertified as a new formal result. The old inline assessment and new imported final phases are distinctly identified in the read-only summary.

All exact argv, complete four-field goal identities, unproved formulas, warnings, literal seven-column CSV continuations and From rows are in the read-only validation outputs. Failed or missing JSON is never promoted to success.

Totals across the explicitly supplied historical/final/native phases: `{"phases": 5, "argv": 69, "complete_wp": 41, "incomplete_wp": 2, "completed_eva": 14, "failed_eva": 0, "csv_files": 55, "csv_rows": 147289}`.

Remaining qualifications:

- Independent and combined WP retain unresolved actual socketClose/backend/callee contracts. Green callers are conditional, not API closure; finite From results do not close arbitrary cleanup paths.
- General Close candidate only guards its own socket member. The admitted socket/network invalid-pointer native controls show that it is not a sufficient safety domain for arbitrary downstream calls. These are candidate-domain holes, not proof of a defect for valid production callers.
- Eva finite fixtures start with actual static initialization, including NULL default context. Interrupted library-entry synthetic heap expansion has no completed target result. Dead successors do not count as caller coverage.
- Native actual source bodies exercise empty-queue/no-group cleanup paths. Abort-only tcpAbort/ipUpdateMulticastFilter/netBufferFree boundaries never supply successful backend behavior.
- Init uses the installed memset model and Typed representation of object bytes/pointers. Its public candidate does not state equality to private static netDefaultContext nor a complete byte functional postcondition. Eva cannot evaluate the model logic memset term; its builtin value results are separate.
- netGetDefaultContext candidate removes irrelevant pointed-context validity but publishes only termination/no writes. Actual return/global dependency and independent initialization gaps remain separate.
- Five reusable template interfaces are consumed into concrete ACSL Importer syntax and original-body C/H views. Other existing source/helper/library contracts remain inline and qualified. Root canonical integration and full reverse-consumer invalidation are pending; lane-private reuse is not project-wide acceptance.
- The two sizeof typedef spellings differ after import. Complete before/after struct definitions and typedef bindings match; the consumption checker normalizes only those sizeof comparison spellings, not source or contracts.
- Native was resumed against the historical inline candidate, before the final importer pass. Body-token identity and matched effective interfaces establish provenance, not a native contract certificate or transfer of earlier proof closure.
- Native ABI/profile observations and sanitizer controls are finite; no general heap/lifetime/callback guarantee. Installed Typed union/model warnings and failed/empty exports remain nonpositive.
- WP reports skipped unsupported alignment and valid-function-pointer RTE guards and Typed union-model warnings from the actual socket source. Those gaps are not discharged by a green selected goal count. Several modular caller local-frame clauses remain unproved.
- Automatic diagnostic baseline has empty SDK fingerprint. Every completed separate setup/formal/native capture has declared full installed and SDK guards; interrupted/failed preparation attempts retain their actual status. The SDK wrapper historical field no_retroactive_primary_or_parse_capture remains unchanged.
- A postprocessing review capture included an unexecuted validator draft that was edited after closure. Its exact original version was hash-verified and restored, with successor edits retained under v2; actual executed review tools and all formal/native inputs remained unchanged. See reader-draft-version-recovery.json.
- Current main-source comparisons are recorded separately from captured private-source evidence. Subsequent shared changes invalidate affected reuse; this report is not a current-main certificate.

Policy and feature tests: 31 + 15; 49 prior seals and 109690 prior files preserved.

Run the package `run_baseline.py --assets RUNNER_PACKAGE --out FRESH_BASELINE`, then `replay_imported.py --run FRESH_BASELINE --out FRESH_PHASE_ROOT` from CycloneTCP. Generated outputs must remain outside specs. The explicit phase/output validator never runs proofs or tests. Existing output paths and absolute historical argv are provenance, not portable command substitutions.

The candidate patch is against the captured dirty snapshot. No shared production source, installed model, central queue or acceptance registry was changed by this TFTP work. The five-repair DHCP bundle and completed combined native supplement remain immutable. Deinit and CloseFile are prepared successors.
