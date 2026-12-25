# BSD IPv4 flag getters

[Evidence](bsd-ipv4-flag-getters-results.json), [annotation patch](bsd-ipv4-flag-getters-annotations.patch).

**socketGetIpPktInfoOption, socketGetIpRecvTosOption and socketGetIpRecvTtlOption each pass 39/39 independent goals**, including eight runtime/initialization checks. All fifteen target From locations pass. The actual socketSetErrnoCode helper passes four independent goals, including its memory access, and its From clause passes in each caller profile. No unrelated functions are recertified.

The profile enables IPv4 and checks the default empty BSD_SOCKET_SET_ERRNO macro expansion. A proof-local header rejects nonempty hooks with a compile-time assertion. Native controls verify the default is accepted, a state-changing custom hook executes its real effect, and that same hook is rejected by the proof header. Ten custom-hook calls cover NULL/non-NULL socket handles and unsigned error codes at 0, INT_MAX, INT_MAX+1 and UINT_MAX. This is a scoped default-hook proof, not a proof of arbitrary application hooks.

The final contracts preserve the existing valid Socket/output/length objects, initialized input fields, and separation domain. Signed socklen_t covers INT_MIN..INT_MAX. Lengths below sizeof(int_t), including negative values, return SOCKET_ERROR and store EFAULT. Sufficient lengths return the exact selected flag as 0/1 and set the returned length to sizeof(int_t). Guarded preservation posts expose unchanged output/errno values without requiring previously unwritten output fields to be initialized.

The first candidate helper post incorrectly equated its unsigned argument with the signed errno field. Independent WP rejected it; printed obligations showed to_sint32(code)==code. The final post specifies the actual `(int_t)` conversion, retaining every uint_t input. The first caller's saved errno was similarly corrected to the full signed field domain. These were specification corrections; executable C did not change.

The original modular caller lost behavior-specific unchanged values when WP merged frames. Three checked preservation posts were added. Two caller obligations still lacked initialization facts for modeled Frama_C_interval returns. Disabling initialization filtering alone did not close them. A checked assertion that the four arbitrary caller inputs are initialized, together with `-wp-no-filter-init`, closes all **14 supplemental goals and 72 selected properties per caller** (42 goals/216 properties total). All fourteen assertions pass combined; ten pass directly in Eva. This caller theorem remains scoped to its constructed storage, while the independent target proofs use their declared contracts.

ASan/UBSan execute **4128770 calls per getter, 12386310 total**, using original option-getter and errno-helper source bodies. Coverage includes 65536 low flag seeds in three uint32 partitions, three object/output positions, seven signed lengths including INT_MIN/INT_MAX, all 256 object byte patterns, complete object/output-array frames, and two minimally initialized controls per getter. This finite coverage does not claim exhaustive uint32 execution.

Six additional native calls validate the IPv4-disabled unsupported-option path, including NULL handles/outputs. Formal parsing in that alternate profile stops at an unrelated NBNS header annotation referring to a removed IPv4 field. The production fallback contracts remain open, and no IPv4-disabled proof is claimed.

The fresh registered replay passes three strict native caller checks, production token/preprocessing equality, frozen input checks, 31 policy tests and twelve feature tests. No executable C, installed model, new axiom or assumed replacement helper changed. Historical unsuccessful runs and diagnostic commands remain in the evidence directory.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-ipv4-flag-getters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_ipv4_flag_getters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_ipv4_flag_getters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_ipv4_flag_getters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_ipv4_flag_getters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_ipv4_flag_getters_helpers.py --run FRESH --out FRESH_HELPERS
~~~
