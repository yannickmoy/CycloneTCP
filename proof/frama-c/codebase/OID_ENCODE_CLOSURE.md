# OID encoder proof closure

[Evidence](oid-encode-closure-results.json), [annotation patch](oid-encode-closure-annotations.patch).

**oidEncodeSubIdentifier now proves95/95 independent obligations, including all21 runtime and initialization checks.** mibEncodeIndex, mibEncodeUnsigned32 and mibEncodePort each prove22/22 modular obligations with that actual helper closure. The three wrappers are registered as independently reviewed. Their no-direct-RTE exception is limited to forwarding bodies; the helper is checked in full.

Five checked assertions relate shifts by7,14,21and28 to division by powers of128, with a matching assertion for each loop step. The remaining-value invariant uses arithmetic division. Contracts, entry domains, executable C and installed models are unchanged; there are no new axioms. The scoped strategy converts shifts and proves every generated child, using the existing Why3 portfolio. Disabling WP mask-tightening also avoids two earlier invariant failures.

A diagnostic exposed a bookkeeping limitation: for a bare shift/division equality, WP prints two true children but records only one as Valid. Those runs remain unsuccessful. Conjoining the valid quotient upper bound avoids that behavior and provides an explicit SMT result for the second child. All five production assertions have both child branches validated. A matched wrong-divisor129 control fails, with value128 as a concrete counterexample; a false zero-value assertion also remains unproved. No supplied verdict or edited result was accepted.

The full-body unfolded caller attempts remain **17/18,17/18and13/14**. Each retains one Unknown exact-byte helper postcondition, despite its independent proof. Their selected properties are149Valid/35Dead/1Unknown for Index and Unsigned32,137Valid/35Dead/1Unknown for Port. All30caller assertions and24target/helper From instances validate. The raw combined attempts remain classified incomplete; no context-only success is promoted to a universal proof.

ASan/UBSan pass **2,360,028 native calls**, using the division-based byte oracle and complete output/cursor frames. Three strict native caller checks, three genuine/false encoding controls, source-token/native-preprocessing identity, frozen inputs,31policy tests and15feature tests pass. Previously recorded write-admitting cursor wrap and cursor/output overlap counterexamples remain outside the specified successful-write domain; no executable repair was made.

The source replay was performed with reviewed=false. Only the three review metadata flags changed afterward; exact before/after registries are pinned, and original manifests/results remain unchanged. Other MIB string/object-ID results retain their historical source bindings and are not automatically recertified.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mib-oid-encode-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 2 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mib_oid_encode_helpers.py --run FRESH --out FRESH_HELPER
python3 proof/frama-c/codebase/verify_mib_oid_encode_context.py --run FRESH --out FRESH_CONTEXT --actual-helper
python3 proof/frama-c/codebase/verify_mib_oid_encode_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mib_oid_encode_native_contexts.py --run FRESH --out FRESH_TYPES
~~~

The actual-body context command still reports unresolved results. The historical85/90record is retained in [MIB_OID_ENCODE.md](MIB_OID_ENCODE.md).
