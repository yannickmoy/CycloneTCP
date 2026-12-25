# BSD byte-valued option getters

[Evidence](bsd-byte-getters-results.json), [annotation patch](bsd-byte-getters-annotations.patch).

**All 6 functions pass 36/36 independent goals each**, including seven runtime/initialization checks per function. All 30 target From locations pass. The actual socketSetErrnoCode helper is independently rechecked at four goals, with its dependency clause also valid in every caller profile. Each function has its own replay; no earlier proof is inherited solely from similar bodies.

- `socketGetIpTosOption`
- `socketGetIpTtlOption`
- `socketGetIpMulticastTtlOption`
- `socketGetIpv6TrafficClassOption`
- `socketGetIpv6UnicastHopsOption`
- `socketGetIpv6MulticastHopsOption`

The feature-enabled x86_64 profile retains the original valid objects, initialized input fields and separation requirements. Signed option lengths include INT_MIN..INT_MAX, and copied fields span the full uint8 domain in formal callers. Short lengths return SOCKET_ERROR and store EFAULT. Sufficient lengths return the exact old field value and length sizeof(int_t). Guarded preservation posts expose unchanged output and errno values without requiring unwritten outputs to be initialized.

The proof-local errno contract checks the actual signed conversion of its unsigned argument. Its compile-time guard accepts only empty BSD_SOCKET_SET_ERRNO expansions. Ten native custom-hook calls exercise actual hook effects for NULL/non-NULL handles and boundary unsigned codes; the nonempty hook is rejected by the proof header. Custom hooks and feature-disabled fallback branches are outside the accepted theorem. Executable C remains unchanged.

Every caller passes **14 supplemental goals and 71 selected properties** (84 goals/426 properties total). Fourteen caller assertions pass combined, ten directly in Eva. A checked assertion retains initialization of arbitrary interval-generated input values, and `-wp-no-filter-init` preserves the guarded postconditions. This constructed-storage result is recorded separately from the independent contract proofs.

ASan/UBSan execute **1376258 calls per function, 8257548 total**, using actual getter/helper source bodies. The checks cover all 256 field values crossed with all 256 object byte patterns, three object/output positions, seven signed lengths including INT_MIN/INT_MAX, complete object/output-array frames, and two minimally initialized controls per getter. Finite tests are not exhaustive execution of all allowed heaps.

The fresh registered replay passes 6 strict native caller checks, production token/preprocessing equality, frozen input checks, 31 policy tests and twelve feature tests. No new axiom, assumed replacement helper or installed model change was introduced. The shared helper contract was previously developed and is reverified in this batch.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-byte-getters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_byte_getters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_byte_getters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_byte_getters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_byte_getters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_byte_getters_helpers.py --run FRESH --out FRESH_HELPERS
~~~
