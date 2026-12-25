# CoAP code and type setters

[Evidence](coap-header-setters-results.json), [annotation patch](coap-header-setters-annotations.patch).

**Both functions remain unresolved.**

- coapSetCode: 19/21 independent goals; caller 7/7, selected properties {'Valid': 64}. Open independent goals: `typed_coapSetCode_assert_header_pointer`, `typed_coapSetCode_assert_code_address`.
- coapSetType: 16/19 independent goals; caller 7/8, selected properties {'Valid': 61, 'Unknown': 1}. Open independent goals: `typed_coapSetType_assert_rte_mem_access_2`, `typed_coapSetType_present_ensures_2`, `typed_coapSetType_present_assigns_part3`.

Typed reports an incompatible byte-to-packed-header cast. The type setter additionally lacks a proved bridge between the bit-field update and its containing byte. Region aborts in existing signed-byte string logic. Checked code-header address assertions do not become trusted assumptions: any open assertion also leaves dependent proofs incomplete. The registry remains unreviewed, and caller results retain the model qualification even where their counters pass.

Lengths 0..3 return ERROR_INVALID_MESSAGE without accessing the header. Only readable, initialized length metadata is required on that path, so read-only messages and unwritten header bytes are permitted. Every long size_t length is accepted, even larger than the fixed buffer capacity, because these setters access only their selected header byte. No fictitious length/capacity constraint was added.

coapSetCode writes byte 1 with the enum value modulo 256, requires that byte writable and does not require its old initialization. Its reached buffer-start pointer must also be an object pointer for the header cast; this was made explicit after the first independent pointer-value gap. That is an additional caller obligation, without requiring the first byte to be initialized or readable. coapSetType writes bits 4..5 of byte 0 with the enum value modulo 4 and preserves the version/token-length bits. It requires the old first byte initialized. Its exact byte postcondition is arithmetic: old_byte/64*64 + (type%4)*16 + old_byte%16. Both contracts have byte-only frames and initialized-output posts. The recorded enum representation is unsigned 32-bit; all values are retained rather than restricting calls to named enumerators.

First independent runs were 14/19 for code and 16/19 for type. Qed-only exports identified the code pointer-value gap and the packed/bit-field mappings. The code contract gained its reached object-pointer requirement and two checked address assertions; the complete batch was replayed. No executable C, library model or proof axiom changed. Neighboring contract-merge warnings are unselected and outside these call-free bodies.

All six From locations validate. The formal callers retain arbitrary full-width enum values and lengths, short errors with unwritten headers, exact byte/truncation checks, neighboring-byte preservation, zero/MAX enum values and SIZE_MAX lengths. Their exact statuses are included above and in the evidence; native success is not used to close formal gaps.

ASan/UBSan tests pass **1712146 actual calls**, 856073 per setter. Each includes all 65536 enum low parts over three high partitions and four long lengths (786432), all first-byte/low-value pairs (65536), all short lengths/first bytes/four enum patterns (4096), four unwritten-header and four actual read-only short messages, and one minimally initialized success. An arithmetic byte oracle checks the result and complete message frames in patterned cases. Code success writes an initially unwritten destination in the extra control; type success initializes only its preserved first byte and length metadata.

Two strict native caller checks, token/preprocessing equality, stable hashes, 31 policy tests and twelve feature tests pass. The active machine model is x86_64 with a four-byte packed CoAP header and 64-bit size_t. Region/Qed diagnostics refer to the first source snapshot; final native, dependency and caller runs refer to the second source.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/coap-header-setters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_coap_header_setters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_coap_header_setters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_coap_header_setters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_coap_header_setters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~

Later source-bound update: [CoAP header wrappers](COAP_HEADER_WRAPPERS.md) adds equivalent conditional common frames and rechecks the actual setters at19/23 (type) and23/25 (code). Historical results above retain their original source hashes.
