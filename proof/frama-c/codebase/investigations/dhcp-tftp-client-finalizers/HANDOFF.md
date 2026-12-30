# TFTP Deinit and CloseFile — source-bound investigation

Both targets received fresh assessment and final independent WP plus Eva→WP attempts using concrete imported interfaces and unchanged actual bodies. Neither target is accepted as fully proved. All review/acceptance/certification flags remain false.

| Final independent target | Valid / exported | Complete export |
|---|---:|---|
| tftpClientDeinit | 17 / 25 | True |
| tftpClientCloseFile | 30 / 32 | True |

Deinit checks NULL before cleanup and clears the whole context afterward. CloseFile returns an invalid-parameter error on NULL, otherwise cleans up, writes CLOSED and returns success. Candidates require only reached socket initialization; no initial state or whole-object initialization is invented. CloseFile uses member-level storage requirements. Absent and closed-socket frames are distinct from the unresolved open cleanup path.

The first baseline selection used the wrong JSON shape and stopped with TypeError before target analysis. Its inputs/logs remain intact. A fresh identity-string selection produced both fixed 15-second diagnostic timeouts and a parsed profile. Forty strict native syntax/preprocessing/Frama setup commands then passed; 22 actual body comparisons and seven matched C/H interfaces passed. The concrete importer pass preserves source tokens and all other body/helper annotations, with an explicit sizeof typedef audit.

The fixed assessment uses seven finite actual-body contexts. The first reached Deinit obstruction is the unsupported logic-memset clause. Actual values and From rows remain separate, and Dead properties do not count as caller coverage. Modular callers, direct targets and actual support bodies are all exported or retained as explicit incomplete attempts. False postconditions, missing requirements and admitted invalid downstream pointers are reported individually.

Native tests exercise both original and annotated unchanged bodies: NULL cases, 256 byte patterns, five empty socket kinds, full context/socket/network frames, and CloseFile with a read-only unused prefix and writable state. Ten candidate-only controls include invalid/protected storage, four admitted downstream-pointer cases, and two deliberately false oracles. Protected memory is an operational observation, not an ACSL mprotect model theorem.

| Native view | Actual checks |
|---|---:|
| original | 1325 |
| candidate | 1325 |

Exact first fault frames/source lines/hashes, control classifications, all actual argv, four-field goal keys, complete literal seven-column CSV continuations and From rows are in the read-only validation outputs. Missing, empty or failed exports are never counted as proof success.

Totals across the explicitly supplied phases: `{"phases": 5, "argv": 74, "complete_wp": 40, "incomplete_wp": 2, "completed_eva": 14, "failed_eva": 0, "csv_files": 54, "csv_rows": 175956}`.

Scope and remaining gaps:

- Deinit requires writable whole-context storage for every nonNULL entry, although an open cleanup path that never returns would not reach its clear; this is a conservative restriction on such nonreturning paths, not a weakest callback domain.
- CloseFile requires writable state for every nonNULL entry, including open cleanup paths that could exit before its state write. This is likewise conservative; NULL and closed sparse-field paths retain their explicit guards.
- Open cleanup remains an unsafe broad candidate domain because only local member storage/initialization is required, not the full actual socket/network/backend/lifetime domain. Admitted controls are not rejected-precondition successes.
- Private catalog source_sites are lexical mentions, not exact definition bindings. The importer stripped-site list and setup C/H audit provide the exact interface binding evidence.
- Init and default-context accessor revisions are retained in source units/catalog but are not reached by these two target bodies. No proof closure is borrowed from them.
- Absent modular frame goals reduce to literal false under missing-open-assigns warnings. This is a modular frame abstraction gap, not only a solver timeout; actual finite NULL-body observations stay separate.
- Both admitted invalid-socket fixtures prove all local entry requirements in modular WP; native actual cleanup rejects those pointer values. These candidate interfaces therefore do not establish safe whole-API domains.
- The retained review_eva.py summary has inherited wording about a prior library-entry interruption. That history belongs to the sealed lifecycle package, not this finalizer batch; every finalizer Eva used no-lib-entry from its first attempt.
- Native protected-page negatives demonstrate operational write failures and are not formal proofs of ACSL valid under a mprotect model.
- Finite open cleanup uses separated actual objects with empty queues/groups; no general alias or arbitrary callback/lifetime preservation claim.
- Both target bodies call the actual CloseConnection body and retain its unresolved socket/backend/lifetime cuts. Callee-first schedules rerun connection, locks and socketClose; no prior successful provider is assumed.
- Eva/From use actual bodies in finite no-lib-entry contexts with actual static initialization. Dead successors are excluded from coverage. Deinit reaches the unsupported logic memset clause; builtin byte-value observations are separate from that unproved model clause.
- Independent Typed WP retains union-model and skipped alignment/valid-function-pointer RTE warnings. A successful export or finite caller count does not establish full API closure.
- The installed memset model/typed object-byte representation, open-call frame and post-cleanup storage obligations remain explicit. No initializer, alias, callback-preservation or clock bridge is added.
- Native excludes nonempty receive-queue freeing, multicast update and TCP abort using explicit abort-only boundaries. Those functions never supply fabricated success. Actual empty cleanup and object/socket/network frames remain finite observations.
- Private templates and source-bound consumption are reusable candidates. Root canonical base lookup is recorded before assessment, after source-based preparation. Main catalog adoption/reverse-consumer invalidation is pending; lane-private publication is not project-wide acceptance.
- Automatic diagnostic baseline has no SDK fingerprint. Every separate setup/import/formal/native capture includes the declared 751 installed share and 32,376 SDK files plus plugin/tool inputs. Current source comparisons remain distinct from historical source-bound evidence.

The annotation-only patch applies to the captured dirty baseline. Policy/feature tests: 31 + 15. Rehashed 50 prior seals / 111916 files without changes.

Reusable sidecars and runners live under `proof/frama-c/specs/{contracts,runners}/packages/tftp-client-finalizers`; all generated evidence is outside specs. Run `run_baseline.py --assets PACKAGE/baseline-profile --out FRESH_BASELINE`, then `replay_v1.py --run FRESH_BASELINE --out FRESH_ROOT` from CycloneTCP. The explicit-path validator does not rerun analysis or tests. The original malformed selection is historical and is not the supported baseline profile.

No production or installed-model changes were made. OpenConnection and OpenFile remain the reserved successors, subject to fresh queue/history dedup.
