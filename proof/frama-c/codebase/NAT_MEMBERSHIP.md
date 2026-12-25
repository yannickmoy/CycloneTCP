# NAT interface membership

[Evidence](nat-membership-results.json), [annotation patch](nat-membership-annotations.patch).

natIsPublicInterface passes **17/17** independent WP goals and natIsPrivateInterface **41/41**, including the private-loop bounds, initialized reads and termination checks. Both are registered. Caller replays close **24/24** supplemental goals and **257/257** selected properties, with no Dead properties. All six From clauses validate. Eva proves 23 of 25 caller assertions directly; WP closes two more.

Both predicates return FALSE for NULL or inactive contexts and otherwise implement exact pointer membership. The full signed bool_t domain is retained, including negative true values. NULL and one-past stored/query pointers may compare equal; interface objects are never dereferenced or modified. Inactive contexts need no initialized interface fields. Empty private lists need no initialized table, and slots after the first match may remain unwritten.

The private context contains a fixed four-element array in the enabled profile. The contract admits any uint_t count, including UINT_MAX, provided an active over-capacity count has an in-bounds match that stops the search. An over-capacity count with no such match falls outside the memory-safety contract; this result does not certify that input. The readable-slot assertion is proved from the count/match condition and the nonmatching prefix invariant. The implementation and configured capacity are unchanged.

The first caller attempt passed all functional WP goals but retained one Unknown inactive-behavior From clause per function when the full signed enable domain was merged at a single call site. Splitting callers into negative, zero and positive enable cases retained the entire domain and resolved both clauses, without changing contracts. Counts zero through four retain separate call sites. UINT_MAX with first-slot and last-slot matches is covered explicitly.

Native ASan/UBSan checks execute **448640 actual calls**: 102400 public and 346240 private, including paired NULL calls. They cover all 625 four-slot combinations of five pointer identities, eight enable values and eight counts. The 26880 active oversized/no-match shapes are explicitly excluded by the safety contract. Full context and pointee objects are compared. Two strict native caller checks, token/preprocessing equality, stable input hashes, 30 policy tests and twelve feature tests pass.

No helper contracts, production C changes or installed-model changes were needed. The selected functions have no pointer casts or indirect calls; generic RTE warnings about unsupported alignment/function-pointer checks add no omitted operation here. No implicit memory-model hypothesis or incompatible-cast/union warning appears in the selected proofs.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nat-membership-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nat_membership_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nat_membership_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_nat_membership_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nat_membership_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
