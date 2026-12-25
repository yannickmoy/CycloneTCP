# MIB spin-lock setters

[Evidence](mib-spin-setters-results.json), [annotation patch](mib-spin-setters-annotations.patch).

Four setters each discharge **14/14 independent WP goals**, including three runtime/initialization checks: ipMibSetIpAddressSpinLock, snmpUsmMibSetUserSpinLock, snmpVacmMibSetViewSpinLock and snmpMibSetSnmpSetSerialNo. **Independent acceptance remains false** because Typed warns about their packed MibVariant union reads. A Region diagnostic aborts while translating the existing string-model axioms. No memory model or executable code was changed.

Each constructed caller passes **11/11 supplemental goals,48 selected Valid properties and10 assertions**. Its local MibVariant integer member is initialized and disjoint from the actual module global; the remaining union bytes stay unwritten. Old/new counter values and commit flags span signed32, with arbitrary ignored lengths and NULL ignored pointers. This specific caller context is accepted with actual helper closure; it is not a theorem about arbitrary mixed-member union representations or aliases. Eva alone validates six of ten assertions, with four completed by WP. No caller path is lost through an invalid precondition or stopping propagation.

The shared actual mibTestAndIncSpinLock helper passes **20/20 goals per profile**, including twelve RTE checks. Its existing preconditions and functional guarantees are retained; the contract now also proves initialized output, termination/exit, and precise dependencies, and is duplicated consistently in its declaration. The native body retains an earlier project fix that wraps INT32_MAX before incrementing and normalizes negative matching counters to zero; this investigation does not change it. Dry-run and mismatch preserve the counter. Every nonzero commit value is supported.

Three initial modular wrappers reached13/14; the missing initialized-output guarantee closes under the separately proved helper refinement. The fourth initial profile failed in an existing SNMP clone annotation referencing fields unavailable without SNMPv3. The SNMP MIB feature selector now enables SNMPv3 consistently with the other SNMP module profiles, and its existing regression test includes this case. V3-disabled parsing remains a separate unresolved profile; no disabled branch was used for success.

All **sixteen target/helper From rows** validate across the four profiles. Initially each counter clause was Unknown despite computed dependencies matching it. Repeating the indirect counter dependency already permitted by its direct source makes all four rows Valid in a matched IP/helper control, then in every final replay. This equivalent specification refinement introduces no new dependency or input restriction.

ASan/UBSan pass **1,048,773 calls per setter,4,195,092 total**:65536 repeated-halfword bit patterns for signed counters, matching/complement values, zero/positive/negative commit values, aligned and offset-one packed input; cross-products of seven signed boundaries at offset-three input; and a fresh input with only its integer written. Complete module-global and input-buffer byte frames match an independent int64 oracle. The native harness compiles each exact original module-global definition with the actual wrapper/helper; unused descriptor tables are omitted because ASan global registration retained unrelated handlers and prevented the first link. Definition text and module source hashes are pinned. No function stub substitutes for the helper.

Each isolated negative control validates a matching increment and unchanged input, then rejects a deliberately false unchanged-counter assertion; all call preconditions are Valid. Strict native caller checks, token/preprocessing equality, frozen input checks,31 policy tests and14 feature tests pass. The first preflight rejection of unnecessary Frama-C-only header includes, initial parser failure, link failure, earlier results and isolated controls are retained. The four wrapper registry entries remain unreviewed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mib-spin-setters-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mib_spin_setters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mib_spin_setters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mib_spin_setters_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_mib_spin_setters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mib_spin_setters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
