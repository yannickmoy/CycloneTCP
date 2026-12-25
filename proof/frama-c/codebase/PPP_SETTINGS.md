# PPP defaults and timeout configuration

[Evidence](ppp-settings-results.json), [annotation patch](ppp-settings-annotations.patch), [caller replay](verify_ppp_settings_context.py), [native controls](verify_ppp_settings_native.py).

Two functions are registered as proved under their contracts: `pppGetDefaultSettings` passes **24/24 independent WP goals**, and `pppSetTimeout` passes **52/52**. The timeout's four actual no-RTOS lock helpers pass another **12/12** helper goals; empty mutex bodies have explicit no-RTE exceptions. No executable C changed.

The defaults function requires writable settings and initializes its six fields to the actual source defaults, including NULL interface and callback pointers. Old fields may be unwritten or contain arbitrary values and non-NULL callbacks. The contract does not certify authentication policy, callback implementations, or random generation; these functions do not invoke callbacks.

The timeout function preserves its two early errors. A NULL interface returns `ERROR_INVALID_PARAMETER`. A readable interface with an initialized NULL PPP-context pointer returns `ERROR_NOT_CONFIGURED`, without requiring its network-context pointer to be initialized or valid. Configured calls require writable PPP-context storage and an initialized, valid network-context pointer for the actual locks. They store every possible 32-bit unsigned timeout exactly, including zero and UINT32_MAX, initialize that field, and change no other memory. No whole-context initialization or additional separation is required.

The timeout proof is scoped to the pinned **no-RTOS backend**. Its definition-side contract is guarded by `_OS_PORT_NONE_H`; the incomplete type in the public-header include cycle prevents placing that field contract there. Default-setting declaration and definition contracts match. Other RTOS lock semantics and concurrency are not certified. PPP is enabled in the recorded profile.

The same-process caller/From replay passes **17/17 supplemental goals and all 158 selected properties**, including the actual lock bodies. All **10 From clauses** validate. The **32 caller assertions** cover initially unwritten settings, arbitrary old scalar fields, non-NULL callbacks and a one-past interface that must not be dereferenced; timeout NULL/unconfigured paths, an unwritten or one-past network context on early failure, exact arbitrary and boundary stores, pointer/field preservation, and an unwritten mutex. Eva proves 28 assertions directly; WP closes the remaining four. The ordinary combined replay separately has 52 Valid target body properties and 32 Valid caller-precondition instances. No Dead property is counted as positive evidence.

Native GCC/UBSan tests execute **512 default-setting calls and 2,064 timeout calls** with the actual no-RTOS lock bodies. They compare complete surrounding object representations with expected field updates over all 256 initial byte patterns, sampled boundary timeouts, repeated defaults and early errors. Callback invocation remains zero. Both caller contexts type-check natively. These finite controls supplement the full-domain independent contracts.

Native preprocessing equivalence, unchanged-input checks, goal-integrity checks, 29 policy tests and nine feature tests pass. Supplemental runs retain the same final production C/H hashes; the later registration run changes only reviewed-target metadata. Evidence is source- and configuration-bound.

Replay from the CycloneTCP root into fresh directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ppp-settings-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ppp_settings_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ppp_settings_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ppp_settings_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_ppp_settings_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_ppp_settings_native.py --run FRESH --out FRESH_NATIVE
```
