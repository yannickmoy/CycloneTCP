# NAT deinitialization — open

[Evidence](nat-deinit-results.json), [annotation patch](nat-deinit-annotations.patch).

**natDeinit remains unproved: 30/34 independent Typed goals pass.** The registry remains unreviewed. Residuals are:

- `typed_natDeinit_call_memset_requires_valid_s`
- `typed_natDeinit_present_ensures_3`
- `typed_natDeinit_present_ensures_4`
- `typed_natDeinit_present_assigns_normal_part4`

Typed warns about incompatible NatContext-to-byte pointer casts at the memset call and byte postconditions. A separate complete Region attempt aborts in the local string axiomatic header at line 62: “Attempt to load int without region.” No report is produced. The installed Bytes model is not adopted; its previously recorded trust issues remain open.

The caller passes all **6/6** supplemental goals and **56/56** selected properties, with no selected Dead properties. Eva proves all eleven caller assertions. Both target From locations validate. Actual netLock/netUnlock and no-RTOS mutex helpers pass **12/12** goals, with reviewed no-direct-RTE exceptions for empty mutex bodies. These are retained as contextual diagnostics, not full-function acceptance: the caller WP log also has cast warnings, and memset effects/postconditions are from the existing library model (“Considered valid”), not a proof of a concrete libc implementation. The independent log reports generated default exits/terminates for memset; no new library assumption or model repair was introduced.

The candidate contract preserves NULL as a no-op. Otherwise it detaches the parent network context's NAT pointer and zeroes/initializes every context byte, including padding. Requirements are writable context, initialized valid netContext, and separation of the context from the parent natContext output field. Unused running/count/table metadata and destination bytes can be unwritten. The function does not free or modify sessions/rules. A subsequent call needs its netContext pointer reestablished; the caller explicitly does so.

The first generic parse rejected the duplicate header contract because core/net.h includes nat/nat.h before NetContext is defined. The complete contract remains on the definition, with a header source note; generated callee interfaces are emitted after complete types. The parser failure and stopped companion launchers are recorded separately from proof attempts.

Native ASan/UBSan checks execute **138496 actual calls** with 256 byte patterns, nine counts through UINT32_MAX, five signed running values, four old parent NAT pointer choices (NULL/live/other/one-past), three unused table pointer choices and NULL-context calls. Exact all-byte reset and complete net/session/rule frames pass per call, even for oversized unused counts. One strict native caller check, token/preprocessing equality, stable input hashes, 31 policy and twelve feature tests pass. No executable C or installed-model changes. Native success does not close the four independent goals.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nat-deinit-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nat_deinit_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nat_deinit_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_nat_deinit_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_nat_deinit_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nat_deinit_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
