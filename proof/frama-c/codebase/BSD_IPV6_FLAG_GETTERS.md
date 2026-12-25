# BSD IPv6 flag getters

[Evidence](bsd-ipv6-flag-getters-results.json), [annotation patch](bsd-ipv6-flag-getters-annotations.patch).

**All 6 functions pass 39/39 independent goals each**, including eight runtime/initialization checks per function. All 30 target From locations pass. The actual socketSetErrnoCode helper is independently rechecked at four goals, with its dependency clause also valid in every caller profile. Each function has its own replay; no earlier proof is inherited solely from similar bodies.

- `socketGetIpv6MulticastLoopOption`
- `socketGetIpv6OnlyOption`
- `socketGetIpv6DontFragOption`
- `socketGetIpv6PktInfoOption`
- `socketGetIpv6RecvTrafficClassOption`
- `socketGetIpv6RecvHopLimitOption`

The feature-enabled x86_64 profile retains the original valid objects, initialized input fields and separation requirements. Signed option lengths include INT_MIN..INT_MAX, and flags span the full uint32 domain in formal callers. Short lengths return SOCKET_ERROR and store EFAULT. Sufficient lengths return the exact 0/1 mask value and length sizeof(int_t). Guarded preservation posts expose unchanged output and errno values without requiring unwritten outputs to be initialized.

The proof-local errno contract checks the actual signed conversion of its unsigned argument. Its compile-time guard accepts only empty BSD_SOCKET_SET_ERRNO expansions. Ten native custom-hook calls exercise actual hook effects for NULL/non-NULL handles and boundary unsigned codes; the nonempty hook is rejected by the proof header. Custom hooks and feature-disabled fallback branches are outside the accepted theorem. Executable C remains unchanged.

Every caller passes **14 supplemental goals and 72 selected properties** (84 goals/432 properties total). Fourteen caller assertions pass combined, ten directly in Eva. A checked assertion retains initialization of arbitrary interval-generated input values, and `-wp-no-filter-init` preserves the guarded postconditions. This constructed-storage result is recorded separately from the independent contract proofs.

ASan/UBSan execute **4128770 calls per function, 24772620 total**, using actual getter/helper source bodies. The checks cover 65536 low flag seeds in three uint32 partitions, three object/output positions, seven signed lengths including INT_MIN/INT_MAX, all 256 object byte patterns, complete object/output-array frames, and two minimally initialized controls per getter. Finite tests are not exhaustive execution of all uint32 inputs.

The fresh registered replay passes 6 strict native caller checks, production token/preprocessing equality, frozen input checks, 31 policy tests and twelve feature tests. No new axiom, assumed replacement helper or installed model change was introduced. The shared helper contract was previously developed and is reverified in this batch.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-ipv6-flag-getters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_ipv6_flag_getters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_ipv6_flag_getters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_ipv6_flag_getters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_ipv6_flag_getters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_ipv6_flag_getters_helpers.py --run FRESH --out FRESH_HELPERS
~~~
