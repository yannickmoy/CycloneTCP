# DHCP option lookup

[Evidence](dhcp-get-option-results.json), [annotation patch](dhcp-get-option-annotations.patch).

**dhcpGetOption remains unresolved: 60/61 independent goals.** The open goal is `typed_dhcpGetOption_assert_option_pointer`, the checked equality between the packed option pointer and its originating byte pointer. Typed hides the cast's subterm definition; downstream proofs can use that still-unproved assertion and therefore do not complete the function proof. Region aborts in existing signed-byte string logic. The registry remains unreviewed.

The supplemental caller passes all twelve goals and 126 selected properties, including all three address assertions. Both From locations and all fifteen caller assertions validate directly in Eva. Packed/flexible-array casts and unsupported alignment notices still qualify the combined result; green caller counters do not remove the independent model gap.

The contract makes lengths up to and including the 240-byte fixed header a no-access case returning NULL. For longer inputs it requires readable, initialized option bytes, while the fixed header may remain unwritten. This whole-option initialization condition is sufficient rather than minimal because option payload bytes are skipped. A guarded addition bound requires `length-sizeof(DhcpMessage) <= SIZE_MAX-255`, excluding the top fifteen size_t lengths in this profile. It prevents wrap in `i+2+option->length`; no claim is made for those excluded gigantic inputs. This is a new caller obligation relative to the old body-derived placeholder contract, not a proved property of callers generally.

The parser skips PAD, stops at END or a truncated ordinary option, accepts zero-length ordinary options and returns only a complete option matching the requested code. PAD and END are never returned even when requested. Posts describe initialized/readable returned header bytes, complete matching extent, immediate-first-match exactness and malformed-first rejection. They do not assert universal earliest match for every later option; the native oracle checks that property on its finite campaign. Four invariants and a decreasing variant specify progress. No separation, helper contract or proof axiom was introduced.

The first independent attempt scheduled 58 goals but hit its 120-second wall limit before exporting a complete report; it is not counted as a proof result. A separate Qed-only export retained all obligations and showed where the byte/structure relation was lost. Three checked address assertions isolate that representation issue, yielding the complete 60/61 replay. The code and length-field address assertions pass after the preceding pointer identity, which remains open. Initial caller replay was 10/12 with two pointer-related postconditions open; the refined caller is 12/12. Both stages and their source snapshots are retained.

ASan/UBSan tests pass **4456933 actual calls**: all code/selector pairs over four first-length patterns and eight extents (2097152), all length-octet pairs over four extents/three byte offsets/three selectors (2359296), all 241 short/header-only lengths with NULL and one-past arguments (482), actual read-only input (2) and an unwritten fixed header (1). A subtraction-bounded byte-parser oracle checks the first returned match, and patterned cases compare all 800 input bytes. Finite tests do not discharge the model gap or cover excluded gigantic lengths.

The active profile has DHCP enabled, a 240-byte fixed message, two-byte option header and 64-bit size_t. One strict native caller check, executable-token/preprocessing equality, stable input hashes, 31 policy tests and twelve feature tests pass. Production executable C and installed models remain unchanged. Region and Qed-only diagnostics are bound to the first source snapshot; all final caller, dependency and native evidence is bound to the second source.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/dhcp-get-option-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_dhcp_get_option_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_dhcp_get_option_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_dhcp_get_option_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_dhcp_get_option_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
