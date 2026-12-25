# Name lookups: conditional termination proved

[Evidence](name-termination-results.json), [configuration patch](name-termination-configuration.patch), [caller replay](verify_name_termination_context.py).

coapGetParamName, igmpGetParamName and mldGetParamName each pass **26/26 independent WP goals**, 78 in total. They are registered under their existing contracts: termination is guaranteed when paramListLen <= UINT_MAX. Larger counts remain allowed, and no termination guarantee is made for them. The previously documented index-wrap nontermination defect remains unfixed.

The correction is a per-target runner option, -wp-variant-with-terminates, supported by the installed Frama-C 33. It checks the loop variant under the existing termination predicate. The former unconditional variant check imposed a stronger obligation than that predicate and left one goal open per function. This option is enabled only for these three reviewed nontrivial predicates, never globally. No C/header byte, precondition, postcondition, loop annotation or installed model changed.

The contracts retain first-match pointer selection and the readable initialized Unknown fallback, memory safety and no memory writes. The table requirements and permitted NULL/one-past names are unchanged. Proofs use the recorded x86_64 widths, Typed memory and the existing explicit local string model; their exact hashes and model assumptions appear in the evidence. There are no callees, assumed helper lemmas, union warnings, incompatible casts or implicit memory-separation hypotheses in the independent proofs. Generic unsupported alignment/function-pointer checks and unrelated debug-format warnings are retained.

The IGMP and MLD full caller replays each pass 14/14 supplemental goals and all 82 selected properties. The first CoAP full caller replay times out at 120 seconds. A separate SMT-only retry passes all 14 supplemental goals and all 77 selected properties. Both attempts are retained; only the completed retry is counted. Together the caller replays close 42 supplemental goals and 241 selected properties.

All three From clauses validate. The 44 bounded caller assertions have 38 direct Eva successes and six Unknown results; the complete replays close all six Unknown assertions. Native checks execute 2,095 actual bounded calls across the real production tables and boundary cases. Eighteen additional source-linked scalar goals validate the large-count guard, nonmatching key examples and unsigned wrap. These scalar checks are not additional production function proofs, and no enormous table call is executed.

Native preprocessing equivalence, caller type checks, input-hash stability, exact independent goal schedules, 29 policy tests, nine feature tests and eight runner tests pass. Historical records remain source-bound; their former unconditional-variant failures are preserved. The configuration patch includes the explicit registration metadata; it adds no ACSL annotation.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/name-termination-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_name_termination_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_name_termination_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
~~~

CoAP SMT-only caller retry: {'scheduled': 14, 'passed': 14, 'properties': {'Valid': 77}}
