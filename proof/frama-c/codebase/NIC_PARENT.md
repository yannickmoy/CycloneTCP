# Bounded NIC parent relationship test

[Evidence](nic-parent-results.json), [annotation patch](nic-parent-annotations.patch), [caller replay](verify_nic_parent_context.py), [dependencies](verify_nic_parent_dependencies.py), [native checks](verify_nic_parent_native.py), [disabled profile](verify_nic_parent_disabled.py).

`nicIsParentInterface` passes **57/57 independent WP goals** and is registered as proved. The complete caller replay passes **40/40 supplemental goals and all 233 selected properties**. Both From clauses validate. All 44 caller assertions validate: 22 behavior/initialization checks and 22 proved pool/context facts; Eva proves 33 directly and WP closes 11. The ordinary caller requirements left Unknown are included in the complete replay. No callee is involved.

For positive interface counts, readable initialized network metadata points to a readable pool containing the initial interface; initialized parent pointers are NULL or stay inside that pool. The comparison target is NULL or a live/one-past object pointer, with no pointee initialization required. All uint32 counts, cycles and self-links remain allowed. The loop terminates by its count bound and writes no memory. TRUE implies inductive parent reachability; NULL targets return FALSE, positive-count self queries return TRUE, and a NULL root parent gives exact pointer identity. Ten invariants, a precise local frame, a remaining-count variant and a proved reachability-step assertion establish these properties without new axioms or assumed lemmas. FALSE iff unreachable is not separately formalized as a universal equivalence.

With count zero, the initial interface may be outside any pool and its parent and the network pool pointer may remain unwritten. The enabled body returns FALSE even when the target is the initial interface. This is the actual branch behavior, preserved in the contract and caller controls. Other fields, including NIC drivers, remain unwritten.

Native GCC/UBSan checks execute **1,159 actual calls**: all 64 closed three-node parent graphs, every initial node and six target classes, followed by seven zero-count cases. An independent transitive-closure matrix supplies the expected result; it is not a replacement bounded walker. Every call also preserves the initialized pool representation. These are finite graph controls, not exhaustive coverage of every count or storage layout.

With all parent features disabled, the actual body directly compares its two pointers. The separate replay passes **3/3 independent goals, 27 Valid properties and eight controls**, covering NULL, live and one-past identities/inequalities with pointee storage unwritten. These alternate branches are not counted as another proved function. The disabled body has no dereference, pointer arithmetic, memory read or indirect call; its only operation is equality of pointers constrained to NULL or object pointers. The tool emits no direct RTE goals for it, so only this branch has an explicit reviewed no-RTE exception. A header view removes only the parent-chain annotation that becomes empty with all features disabled; native preprocessing confirms identical selected executable bodies.

Enabled and disabled inputs remain unchanged. Native caller type checks, production preprocessing equivalence, 29 policy tests and nine feature tests pass. No executable production C or installed model changed. The accepted profile is x86_64 with Typed memory. Generic unsupported alignment/function-call guard classes and unrelated legacy physical-interface contract-merge warnings remain visible; this function has no indirect calls and all selected replay properties validate. No Dead/unreachable property is counted as positive evidence. Other untested configurations remain outside this checkpoint.

Replay from the CycloneTCP root into fresh directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nic-parent-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nic_parent_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nic_parent_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_nic_parent_native_context.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_nic_parent_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nic_parent_disabled.py --run FRESH --out FRESH_DISABLED
```
