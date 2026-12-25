# PPP frame checksum

[Evidence](ppp-fcs-results.json), [annotation patch](ppp-fcs-annotations.patch), [caller replay](verify_ppp_fcs_context.py), [native bitwise comparison](verify_ppp_fcs_native.py).

`pppCalcFcs` passes **27/27 independent WP goals** and is registered as proved. The theorem covers memory safety, termination, no memory writes, and the exact recursive fold through the source-defined FCS table followed by the 16-bit complement. Input bytes must be readable and initialized. There is **no additional length cap**. At length zero the function returns zero and permits NULL or one-past input pointers. The target has no callees.

The recursive logic definition decreases its integer length to the base case. Two loop invariants retain the index bound and exact accumulator fold; the frame contains only the index and accumulator, and remaining length is the variant. Three checked assertions establish a general byte-XOR bound, the masked-byte range and the concrete table-index range. All three are included in the independent schedule; none is assumed or admitted. The specification stays on the definition because the immutable static table is not exposed by the public header.

The Typed proof records `fcsTable` as aliased, avoiding an implicit input/table separation requirement. Source constant initialization is enabled. No installed model was changed. A target-specific strategy in the existing strategy file applies the built-in checked `Wp.modmask` transformation before the existing Memory strategy. It rewrites the byte mask into a form the solver can bound. The general strategy defaults for other targets are unchanged.

The full same-process caller/From replay passes **33/33 supplemental goals and all 76 selected properties**. The From clause validates, including the loop-condition and table-index dependencies. The **28 caller assertions** cover arbitrary four-byte contents at each constant prefix length zero through four, exact fold results, preserved input bytes, NULL and one-past empty calls, and the `123456789` check value `0x906e`. Eva directly validates three assertions; WP closes the remaining 25. No Dead property is counted as positive evidence.

The ordinary combined replay is retained separately: 18 target properties are Valid, four Partially proven and one Unknown, with all 16 caller-precondition instances Valid. Its partial termination, result and frame statuses depend on an unresolved fold-invariant status. The complete same-process replay above validates every selected property; the ordinary statuses have not been relabeled.

Native GCC/UBSan controls execute **74,756 actual calls** against an independently written reflected bit-by-bit recurrence. They cover every one-byte and two-byte input, 256 patterned buffers at lengths zero through 32, the check vector, NULL/one-past empty calls, and every prefix length of a byte view of the immutable table. Every input frame is preserved. All 256 table entries also match the bitwise step calculation. This finite comparison supplements the exact table-fold proof; universal equivalence with the polynomial algorithm is not claimed as a separate formal theorem.

Diagnostics are retained. The first specification used an unsupported `const` qualifier on a logic parameter; the second caller used an array where ACSL requires an explicit element address. After those fixes, the remaining upper table-index bound stayed open with the original, Memory and HexBounds strategies. Checked range facts exposed the final scalar assertion, and the mask tactic closed it. Three diagnostic selectors produced empty reports and are not accepted as evidence. An attempted tactic header was rejected for duplicate strategy definitions across translation units; moving the single definition to the normal strategy file resolved that setup error. Earlier incomplete and partial reports remain available.

Native preprocessing equivalence, unchanged-input checks, goal-integrity checks, 29 policy tests and nine feature tests pass. Supplemental runs match the final production C/H and strategy hashes; subsequent registration changes only reviewed-target metadata. No executable C changed. Evidence is bound to the recorded PPP-enabled x86_64 profile.

Replay from the CycloneTCP root into fresh directories:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ppp-fcs-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ppp_fcs_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ppp_fcs_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ppp_fcs_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_ppp_fcs_native.py --run FRESH --out FRESH_NATIVE
```
