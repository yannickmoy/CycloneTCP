# IPv4 prefix comparison

[Evidence](ipv4-prefix-compare-results.json), [annotation patch](ipv4-prefix-compare-annotations.patch).

ipv4CompPrefix passes **65/65 independent goals** and is registered. Caller replays close **38/38** supplemental goals and **32/32** selected properties, with no Dead properties. Four target From locations and the helper From clause validate. Eva proves five of ten caller assertions directly; WP closes the rest. The actual swapInt32 body is independently rechecked with **2/2 goals** and is not counted as a new production proof.

The contract admits every uint32 address pair and every size_t length. Length zero returns TRUE. Lengths 1..31 compare the corresponding network-order masks. Length 32 compares the complete addresses. Every larger length, including SIZE_MAX, returns FALSE. The function writes no objects and uses no caller memory. No input-range restriction was added to make the shift checks pass.

The initial attempt closed 47/48 independent goals but its combined replay crashed with Z.Overflow. WP instantiated a shift by SIZE_MAX inside the inactive partial-length postcondition. The final specification uses a bounded logical length outside that behavior; it is exactly the original length whenever the partial behavior applies. This changes neither the applicable theorem nor the accepted inputs. The caller assertion uses the same bounded expression.

The first dependency clauses also incorrectly classified the final comparison's address inputs as indirect-only. Computed From dependencies showed direct address dependencies and a direct length dependency while building a partial mask. These clauses were corrected and all validate. This is a specification correction, not a C change.

Path splitting left the full-length equality goal open: comparing uint32 values masked with UINT32_MAX must equal comparing the values themselves. A focused diagnostic closed it with two checked mask-to-modulo rewrites. The final strategy is scoped to the named full-length postcondition and included in both independent and caller replays. There are no added axioms, assumed lemmas or body assertions. The second complete run closed 64/65 goals; the final run closes all 65.

Native ASan/UBSan checks execute **3146784 actual calls**: 65536 word patterns, four XOR differences, twelve lengths including UINT32_MAX and SIZE_MAX, plus all 33 ordinary prefix lengths crossed with each of 32 differing bits. A numeric byte/bit oracle checks prefix equality independently of the implementation's word-mask formula. Actual target and swapInt32 bodies are linked. The helper's no-direct-RTE exception is reviewed: unsigned masks and fixed in-range shifts only.

One strict native caller check, token/native-preprocessing equality, stable target/helper input hashes, 31 policy tests and twelve feature tests pass. Production C and installed models are unchanged. No selected incompatible-cast, union or implicit memory-model hypothesis warning appears.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv4-prefix-compare-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv4_prefix_compare_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ipv4_prefix_compare_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_ipv4_prefix_compare_helpers.py --run FRESH --out FRESH_HELPER
python3 proof/frama-c/codebase/verify_ipv4_prefix_compare_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ipv4_prefix_compare_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
