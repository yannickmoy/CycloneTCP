# DNS name parsing: byte-model limits, conditional progress and comparison diagnostic

[Evidence](dns-parse-results.json), [annotation patch](dns-parse-annotations.patch), [caller replay](verify_dns_parse_context.py), [native/reference controls](verify_dns_parse_native.py), [scalar wrap checks](verify_dns_parse_wrap.py).

**dnsParseName remains unproved and unregistered.** Its final independent run closes **60/72 WP goals**. Twelve remain open: four byte-span invariant obligations, two initialization checks, two memory accesses, one pointer-value check, one masked-shift overflow check and two recursive-call preconditions. Typed reports incompatible packed-header-to-byte-pointer casts. These warnings prevent acceptance regardless of green subgoals; the remaining shift obligation is not a reproduced signed-overflow defect.

The full caller replay reports **16/16 supplemental goals and all 91 selected properties Valid**, but it retains packed-header/byte-pointer cast warnings and is not accepted as a complete caller certificate. Eva proves eleven of the twelve caller assertions directly; WP closes the input-frame assertion in that limited model. The From clause now validates after explicitly including the starting position as a direct returned-offset dependency and label bytes as indirect control dependencies. No Dead property is counted as positive evidence.

Eva originally replaced recursive calls with the function's unproved specification and pruned two concrete controls. Four unfoldings still reached that fallback at the guard entry. A scoped setting of **five recursive calls** reaches the actual guard for the compiled recursion limit of four and removes the fallback completely. This setting changes analysis precision, not the allowed inputs. The proof policy now validates that opt-in value, with a new test rejecting negative, boolean and string depths. Other entry contexts retain their previous options.

The candidate termination clause explicitly guarantees termination for early guards (recursion limit reached, position before the header, or position at/past length) and for active scans with length <= SIZE_MAX-DNS_LABEL_MAX_SIZE. Larger lengths remain allowed, with no total-termination claim. A checked recursion measure and loop variant are interpreted under that predicate using the explicit per-target variant-with-terminates option. Closing those obligations does not repair the unproved memory invariants or recursive preconditions.

The qualification is necessary for the recorded progress argument: a label length of 63 advances position SIZE_MAX-51 to 12 under 64-bit unsigned arithmetic, and the addition-based length check does not reject the wrapped sum. Eighteen checked scalar goals establish the step's residue/bounds, concrete wrap and failed rejection; seven native scalar calls agree. For repeated 63-byte labels, positions congruent to 12 modulo 64 stay in the loop guard at length SIZE_MAX. **No huge message was allocated or parsed, and no valid huge C allocation or whole-function nontermination certificate is claimed.** Scalar projections are source-linked diagnostics, not assumptions or additional production proofs. Their lack of memory RTE is an explicitly reviewed exception.

The parser contract requires readable initialized post-header bytes only when the initial scan is active. Header bytes need not be initialized. Empty NULL/one-past cases and every size_t position/uint_t recursion level remain in scope. Returning results are zero or an offset after the header and within the supplied length. Four loop invariants retain bounds, entry guards and the guarded byte-span properties. Declaration and definition match. No size cap was added as a precondition, and no executable C changed.

Native GCC with address/undefined-behavior sanitizers executes **1,179,747 parser calls**, comparing the actual recursive body with an iterative reference. It covers every two-byte prefix at lengths 13, 14 and 80 and six recursion levels, plus position/length/depth boundaries and empty NULL/one-past/guarded huge-count calls. It includes compression cycles and retains complete input frames. This finite validation does not close the universal memory-model obligations.

A separate actual-body diagnostic makes **512 dnsCompareName calls**: every compression-tag byte, each active recursion level and two different names, with the pointer's second byte absent. Every call returns zero (equality) because the malformed-pointer branch returns FALSE. dnsParseName rejects the same truncated encoding. The inspected DNS-client and LLMNR-responder paths call the parser before comparison and reject that malformed input; no network reachability or surrounding-caller failure is established. dnsCompareName has not received a complete function proof or an implementation fix.

The first independent attempt hit its wall-time limit; a Qed-only diagnostic closed 51/69 goals. After preserving the inactive-entry guard, a bounded SMT replay closed 58/71 under the then-unconditional termination candidate. Qualifying termination produced the final 60/72 schedule. A Region experiment aborted while translating an included string-library axiom, with no completed proof report. These attempts and the unsuccessful recursion fallback are retained. The final replay uses a one-second SMT strategy to export all unresolved obligations rather than repeat expensive memory tactics on unsupported casts.

Native preprocessing equivalence, caller types, source/input hashes, scalar goal integrity, 30 policy tests and nine feature tests pass. The profile uses a 12-byte packed DNS header, 64-bit size_t, 32-bit uint_t and recursion limit four. Other recursion-limit configurations are not certified. No installed model changed.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/dns-parse-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_dns_parse_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_dns_parse_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_dns_parse_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_dns_parse_wrap.py --run FRESH --out FRESH_WRAP
~~~
