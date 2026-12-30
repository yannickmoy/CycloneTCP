# Combined TFTP OpenFile / ReadFile integration validation

This package composes the retry-preserving successor OpenFile repair with the unchanged ReadFile local-counter repair. The earlier all-nonzero-error cleanup patch remains historical. Only `ERROR_INVALID_PARAMETER` triggers immediate close/CLOSED/return; other initial send errors keep the original formatted-packet retry path. Neither this repair nor its tests guarantee transport success.

Reusable drivers accept explicit baseline/assets/output paths. Existing `tftp-client-open` and `tftp-client-io` packages supply the preserved candidate interfaces, materialization/importer and capture wrappers. No installed model, helper body, or executable target is replaced to obtain a successful proof. Formal runs use original-body ACSL Importer views with unchanged candidate interfaces; model and helper cuts remain explicit. Main integration and acceptance are coordinator-owned.

1. `prepare_combined.py` composes the two historical delivered patches in both orders.
2. `prepare_retry_variant.py` makes the narrowly justified OpenFile successor, preserving the ReadFile delta, then prepares both existing final profile views.
3. `prepare_native_v3.py` prepares native matrices and actual transient-path helper units. Earlier preparation/link failures are retained in the evidence.
4. `run_transient_v2.py` under `run_captured.py` checks finite actual send/UDP/allocator/retry behavior. Linker `--wrap=malloc` returns NULL while a test flag is set and otherwise delegates to `__real_malloc`. This is explicit resource-failure injection, not proof of actual operating-system exhaustion. No successful network backend is supplied; excluded downstream dispatch aborts.
5. `run_final_sequence.py` runs the two focused native matrices, fresh imports, then fresh Eva and independent/target-containing WP for OpenFile and ReadFile only. Existing helper proofs are qualified references, not rerun or inherited certificates. The fixed budgets remain 120-second wall/one-second prover/one prover job.
6. `prepare_alias_revision.py` changes only the stale `proofReadAlias` expected position4 to repaired position2; `run_alias_sequence.py` performs only this caller Eva→target-containing WP. The earlier capture and false assertion remain historical.
7. `validate_integration_v5.py` takes `--root` and fresh `--out`; it reads reports without invoking analyses, checks captures/argv/nonempty strict goal schedules and literal seven-column CSVs, and retains missing/failed exports as nonpositive. `finish_integration.py` performs patch/source reconciliation and the policy/feature tests after proof captures close.

All logs, captured inputs, binaries and exports belong outside this source package. Historical baseline fingerprints lack the later SDK/runtime capture; substantive phases have separate full runtime/SDK wrappers. Finite native results, conditional modular results, candidate publication, coordinator integration and proof acceptance are distinct. Reviewed, accepted and certified remain false.

Preparation requires the captured pre-repair source tree and explicit historical baseline profiles. Current main already contains the combined repair; use its hash only as the separately checked integration result, not as the original input to the before/after materializer. The final reusable-publication inventory binds new scripts plus unchanged Open/IO contract and runner dependencies.

Legacy runtime-v4 explicitly excludes __pycache__ under project/tool/input roots and enumerates supplied Why3 configs rather than the newer main default-config discovery. The separate complete Python stdlib root includes its caches. These captures do not inherit later main runtime-discovery coverage; -B prevents bytecode writes, not all cache reads.

Current publication uses render_and_seal_v7.py. Earlier reader/report versions remain immutable lineage. The first wrapper launch failed before capture; validation-02 preserved an overly strict standalone memPoolAlloc symbol check. Validation-03 checks actual whole allocator source/build arguments and linked osAllocMem/__wrap_malloc; no standalone-symbol reachability is inferred.
