# Feature-dependent core interface setters

[Evidence index](net-feature-setters-results.json), [annotation patch](net-feature-setters-annotations.patch), [context replay](verify_net_feature_setters_context.py), [dependency replay](verify_net_feature_setters_dependencies.py), [disabled-profile replay](verify_net_feature_setters_disabled.py), [native context checks](verify_net_feature_setters_native_contexts.py).

`netSetVlanId`, `netSetVmanId` and `netSetPhyAddr` each pass **39/39 independent WP goals**. `netSetSwitchPort`, `netEnablePromiscuousMode` and `netSetParentInterface` each pass **29/29**, totaling **204/204** for the substantive enabled bodies. All six are registered as proved. The ordinary combined runs contain **129 Valid body properties** and **93 Valid caller requirements**. The actual no-RTOS lock chain passes **12/12 closure goals**; its empty mutex bodies are dependency checks, not new meaningful functions.

VLAN/VMAN setters reject precisely values whose low 12 bits are all ones. All other bits are preserved: the 65,520 accepted values include 0xFFFE, and there are 16 rejected values. The PHY setter accepts addresses 0..31 and rejects 32..255. Switch-port values cover all 0..255; promiscuous mode retains the full signed bool_t value without normalization. The parent setter accepts NULL, self-reference, live unwritten objects and one-past pointers without dereferencing the parent. This proves the setter's store; it does not establish traversal properties for a resulting parent graph.

NULL interfaces retain their early error return. Invalid VID/PHY values can return before dereferencing a non-NULL unreadable/one-past interface. Only successful stores require valid interface storage and an initialized valid network-context pointer. No old target initialization, parent-pointee validity or separation requirement is introduced. Only the selected field is changed and initialized. The contracts match the actual precedence of parameter checks.

All **81 enabled caller controls** are validated. Eva proves 61 directly; complete same-process WP closes 20 remaining value/preservation checks, passing **108/108 supplemental goals**. The selected property table has **458 Valid properties** and three original-context From clauses marked Unknown. All **21 dependency clauses** validate across original and supplemental contexts. For each VLAN/VMAN setter, separate upper-nibble cases retain arbitrary low values 0..4094 plus the reserved 4095 case, covering every 16-bit input. Separate PHY intervals cover all 256 addresses. Those contexts validate **12 From clauses** and **216 caller requirements**. The original Unknown rows remain in the evidence; supplemental arbitrary stored-value postconditions are handled by independent/original-context WP.

The separate profile with Ethernet, virtual interfaces, VLAN, VMAN and port tagging all disabled passes **13/13 independent goals**, all **12 disabled caller controls**, and **six From clauses**. Five setters return ERROR_NOT_IMPLEMENTED without reads or writes. Disabled promiscuous mode still rejects NULL but returns NO_ERROR for a non-NULL unreadable/one-past interface without touching it. These fallback results are not counted as additional meaningful function successes.

For that disabled proof, a reduced unit contains exact selected bodies and original declaration contracts. Native preprocessing confirms each body matches the original source, and the complete original translation unit passes native syntax. Frama-C rejects an unrelated parent-chain annotation after its feature guard leaves an empty block. A header view omits only that inactive block; C tokens are identical and selected contracts remain intact. Original diagnostics are retained. The enabled profile and this all-disabled profile are checked separately; mixed configurations, arbitrary RTOS backends and other machine profiles are not certified.

Declaration and definition contracts match in both reviewed profiles. All six enabled contexts, three supplemental dependency contexts and six disabled contexts pass native type checks. Disabled original/view caller bodies also have identical preprocessed C tokens. Native production-source preprocessing matches the saved baseline, accepted input hashes remain unchanged, and 29 policy tests plus nine feature tests pass. No production C changed. Generic unsupported WP guards and unrelated netStart callback-type warnings remain outside this checkpoint. The separate [Bytes aggregate-copy limitation](COPY_MODEL_REVIEW.md) remains open; these proofs use Typed scalar and pointer stores.

Replay from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/net-feature-setters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_net_feature_setters_helpers.py --run FRESH --out FRESH_LOCKS
python3 proof/frama-c/codebase/verify_net_feature_setters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_net_feature_setters_disabled.py --run FRESH --out FRESH_DISABLED
python3 proof/frama-c/codebase/verify_net_feature_setters_native_contexts.py --run FRESH --out FRESH_NATIVE --extra-entry FRESH_CONTEXT/from-cases/netSetVlanId/entry.c FRESH_CONTEXT/from-cases/netSetVmanId/entry.c FRESH_CONTEXT/from-cases/netSetPhyAddr/entry.c
```

Exact original dependency and native commands, schedules, hashes and diagnostics are indexed above.
