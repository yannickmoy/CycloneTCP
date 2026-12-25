# NDP option lookup

[Evidence](ndp-get-option-results.json), [annotation patch](ndp-get-option-annotations.patch).

**ndpGetOption remains unresolved: 50/55 independent Typed goals and 9/11 supplemental caller goals.** The independent gaps are the byte-to-structure address assertion and four returned-storage/functional posts. Typed reports conversions between byte pointers, the packed NdpOption structure and the returned void/signed-byte view. Other goals may use the unproved address assertion; their individual success is not a complete proof. Region aborts in an existing signed-byte string-logic term without a region. Historical Bytes results in [packet follow-up](PACKET_FOLLOWUP.md) retain their original provenance and the later [Bytes model limitation](BYTES_CODEC_REVIEW.md). The target registry records this fresh Typed attempt as unreviewed.

Both From clauses validate in the recorded caller. All fourteen caller assertions are Valid directly in Eva. The final caller report has 123 Valid and two Unknown selected properties: returned-option matching/bounds and the exact first-header result. The function has no callees. No axioms or library models were added or changed.

The contract retains the existing conservative `length <= SIZE_MAX-2048` bound, so it is not a theorem over every size_t length. At length zero or one the function makes no access and returns NULL; NULL and one-past input pointers are allowed. Longer input requires the full readable initialized byte extent, preserving the existing promise of an initialized readable eight-byte region on non-NULL return. Added posts require a returned pointer to identify a matching positive-length option at an eight-byte-aligned offset whose complete extent fits the input. They also specify NULL for a zero or oversized first option and the original base pointer when that first option is valid and matches. The full earliest-match property for arbitrary multi-option sequences is checked by the finite native oracle, not claimed as an additional universal postcondition.

This getter rejects a truncated option before considering its type, including a matching truncated option. Selector 255 is the wildcard. The caller retains first/second matches, duplicates, wildcard, zero/oversized lengths, truncated matching and zero tails, missing types, full uint8 selector values, exact input-frame assertions and initialized return extents.

Native ASan/UBSan tests execute **4456454 calls**. A bounded byte-parser oracle uses uint64 offsets and subtraction-based bounds checks, without packed structure casts. It exercises every option-type/selector pair across four first-length patterns and eight extents, plus every pair of length octets across four extents, three input offsets and three selectors. Whole input storage is compared after each call. NULL/one-past no-access cases and actual static-const input are included. These finite tests retain the observed first-match behavior but do not replace the open representation proof or establish behavior outside the length bound.

One strict native caller check, token/preprocessing equality, stable hashes, 31 policy and twelve feature tests pass. No production executable or installed-model changes.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ndp-get-option-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ndp_get_option_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ndp_get_option_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ndp_get_option_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ndp_get_option_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
