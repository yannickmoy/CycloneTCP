# Core interface status getters

[Evidence index](net-status-getters-results.json), [annotation patch](net-status-getters-annotations.patch), [context replay](verify_net_status_getters_context.py), [actual lock replay](verify_net_status_getters_helpers.py), [native context checks](verify_net_status_getters_native_contexts.py).

`netGetLinkState`, `netGetLinkSpeed` and `netGetDuplexMode` each pass **27/27 independent WP goals**, totaling **81/81**. All three are registered as proved. The ordinary combined runs contain **60 Valid body properties** and **48 Valid caller requirements**. All **six From clauses** validate. The actual no-RTOS lock chain passes **12/12 closure goals**; its empty mutex bodies are dependency checks, not new meaningful production-function successes.

A NULL interface returns the documented default: FALSE, NIC_LINK_SPEED_UNKNOWN or NIC_UNKNOWN_DUPLEX_MODE. Non-NULL calls require readable interface storage, an initialized valid network-context pointer, and initialization only of the selected status field. They return its entry value and change no caller storage. No separation requirement is introduced. These functions preserve the stored value rather than normalizing it: link state covers the entire signed bool_t range, and speed/duplex cover all unsigned 32-bit values in the reviewed profile, including unnamed enum values.

All **27 caller controls** are validated. Eva proves 18 directly; same-process Typed WP closes nine arbitrary-value/preservation equalities, passing **42/42 supplemental goals** and all **213 selected properties**. These include the actual helper bodies, every caller requirement and From clause. Controls check NULL defaults, arbitrary values, endpoints, preservation of the stored field and arbitrary interface-ID metadata, and unwritten name/mutex storage.

Declaration and definition contracts match under the existing no-RTOS guard. This checkpoint uses the actual pinned no-RTOS backend and x86_64 feature profile. Native static assertions confirm signed 32-bit bool_t and unsigned 32-bit speed/duplex representation. All three contexts pass native type checks; the adapter only supplies matching declarations for Frama-C builtins and the limits header used by those assertions. The selected getter bodies have no feature-disabled fallback branch. Other machine/backend profiles are not certified here.

Native preprocessing matches the saved pre-annotation core source, accepted input hashes remain unchanged, and 29 policy tests plus nine feature tests pass. No executable C changed. An unrelated netStart callback-type conversion warning and merged duplicate endian declarations remain outside the selected call chain; generic unsupported WP guards remain outside this checkpoint. The separate [Bytes aggregate-copy limitation](COPY_MODEL_REVIEW.md) remains open. These proofs use Typed scalar reads.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/net-status-getters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_net_status_getters_helpers.py --run FRESH --out FRESH_LOCKS
python3 proof/frama-c/codebase/verify_net_status_getters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_net_status_getters_native_contexts.py --run FRESH --out FRESH_NATIVE
```

Exact dependency and native commands, schedules, hashes and diagnostics are indexed above.
