# MIB context-pointer bindings

[Evidence index](mib-bindings-results.json), [annotation patch](mib-bindings-annotations.patch), [context replay](verify_mib_binding_context.py).

The Load and Unload functions in the SNMP, USM, VACM, Community and Framework MIB implementations pass **45/45 independent WP goals**: six for each load and three for each unload. All ten are registered as proved under the stated models and requirements. The original context runs have **65 Valid body properties**, **25 Valid load-call requirements**, and **15 Valid From clauses**. Unloads have no parameter requirements. There are no callees.

Each load stores the supplied pointer, initializes the global slot and returns NO_ERROR. Each unload clears and initializes the slot, ignoring its argument. Only the context-pointer slot is written. Pointee contents may be unwritten, and no separation restriction is imposed. The actual global definitions are used. Previously required global validity follows from static storage.

Loads require NULL or `\object_pointer((char *)context)`: live object storage or one-past a nonempty object. This replaces the earlier requirement for a readable full SnmpAgentContext. It does not cover zero-size allocation pointers, stale pointers or opaque integer-created addresses. The initial unrestricted Bytes proof stopped at 4/5 goals because the pointer-to-integer storage model needs object provenance. Typed also stopped at 4/5 with incompatible-cast warnings and is not accepted. The explicit provenance requirement alone still left the goal open. A proved assertion exposes a readable byte at the pointer or immediately before it, allowing the existing Bytes pointer-address lemma to apply. The assertion is proved, not assumed; no model axiom was added.

The pointer cases cover NULL, unwritten context storage, one-past storage, a self-reference to the MIB base, and an existing stored self-reference. Unload cases include live, one-past, self-referential and already-null pointers. Both Frama-C and native GCC check the self-reference alignment. Generic unsupported WP alignment guards remain outside this checkpoint. The reviewed zero-RTE exception is explicit: these bodies only write statically allocated pointer fields, without parameter dereferences or unsafe arithmetic. Nonempty exact-pointer, initialization and frame goals are mandatory.

All **78 original context controls** are validated across Eva and WP. Eva proves 70 directly; eight arbitrary metadata-preservation equalities need a supplemental replay. That replay adds a proved disjoint-field assertion and proved preservation assertions after each call, retaining all original controls and executable harness code. It passes **60/60 supplemental goals** and all **220 selected properties**. This includes the added assertions, body properties, From clauses and caller requirements; no failed property is hidden by a narrower goal filter.

The supplemental replay retains the exact global storage declaration and actual load/unload implementations, while excluding unrelated MIB descriptor-table initializers from its analysis unit. Native preprocessing confirms the storage declaration is identical, and token comparison confirms the harness C is unchanged. The original full-module Eva evidence is retained. The source contracts, RTE generation and call requirements remain intact. Attempts without the per-call assertions and with the full module are retained as diagnostics, not accepted evidence.

Native preprocessing of all five production implementations is unchanged from the pre-annotation snapshots. Accepted runs retain unchanged input hashes. The 29 policy tests and nine feature tests pass. No executable production C changed. These are storage/metadata correctness results, with no claim about authentication, encryption or cryptographic security. Other machine and feature profiles remain outside this checkpoint.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mib-bindings-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mib_binding_context.py --run FRESH --out FRESH_CONTEXT
```

Exact dependency, native and diagnostic commands are indexed above.
