# MLD group matching

[Evidence](mld-group-match-results.json), [annotation patch](mld-group-match-annotations.patch).

`mldNodeMatchGroup` remains open at **32/44 independent goals**, with four runtime/initialization goals. Twelve obligations remain: complete/disjoint behavior selection, eight memcmp input validity/initialization requirements, and two active-path result properties. Typed reports IPv6 aggregate-to-byte pointer warnings. A one-second ordinary portfolio and explicit addressable-global/constant-initialization controls give the same 32/44. Region aborts in the existing string axiom with an integer load lacking a region. No memory-model change is adopted.

The contract retains the short circuits. Inactive state zero ignores the search pointer, including NULL/one-past, and neither address needs initialization. Every nonzero uint32 state activates address matching. The 16 query bytes must then be readable/initialized; the stored group address needs initialization only when the query differs from the actual IPV6_UNSPECIFIED_ADDR constant. Queries may alias the stored group address. The result is boolean: inactive is false, wildcard is true, otherwise memcmp equality decides. No separation or restricted enum/byte values are assumed.

The ordinary caller has **6/17 supplemental goals, 92 Valid/13 Unknown/four partial selected properties**. Nine of sixteen controls are Valid, five Unknown and two partial; Eva alone has nine Valid/seven Unknown. Two of three From clauses validate; wildcard dependencies remain Unknown. These are incomplete diagnostic counts, not a context proof: Eva cannot evaluate the logical memcmp result, takes spurious comparison branches, prunes partial assertion paths and encounters a spurious uninitialized stored-address requirement on the wildcard call.

Two isolated model clones expose only the existing memcmp_zero axiom. A quantified zero-equivalence postcondition does not resolve the issue (5/17 caller goals). Explicit sixteen-byte equal/different implications recover the concrete wildcard branch in Eva but leave general comparisons and target preconditions unresolved. Both are assumed external libc summaries, not verified implementations; neither clone nor any new axiom is installed or adopted.

The isolated controls expose a caution: the original wildcard caller reports its positive assertion Valid **after rejecting a spurious callee-precondition path**, so that positive result is not accepted. With the explicit sixteen-byte summary, the second comparison is correctly Dead rather than invalid; the target's conditional initialization precondition still remains Unknown. The separate inactive NULL control has a genuine Valid result and rejects a deliberately false result, with both comparisons legitimately unexecuted. Dead checks are not counted as proofs.

Native ASan/UBSan checks pass **2,359,300 calls** using the original predicate, actual IPv6 constants and host libc: every query/group byte pair at all sixteen positions in inactive and active states, four states for self aliases, full group/query frames, and four NULL/one-past/unwritten/wildcard controls. The 128-bit address space is not exhaustively enumerated. These tests do not replace the missing formal proof or certify libc.

The existing local string model supplies memcmp's contract and zero-equivalence axiom; Frama-C generates missing termination/exit clauses. The host implementation is not proved here. Strict native caller checks, token/preprocessing equality, frozen input checks, 31 policy tests and 14 feature tests pass. Executable C, installed models and maintained library models are unchanged. Registry reviewed remains false.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mld-group-match-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mld_group_match_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mld_group_match_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mld_group_match_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mld_group_match_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
