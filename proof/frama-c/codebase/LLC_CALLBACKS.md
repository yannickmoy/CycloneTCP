# Ethernet LLC callback registration

[Evidence](llc-callbacks-results.json), [annotation patch](llc-callbacks-annotations.patch), [caller replay](verify_llc_callbacks_context.py), [disabled fallback](verify_llc_callbacks_disabled.py).

ethAttachLlcRxCallback and ethDetachLlcRxCallback each pass **18/18 independent WP goals**, 36 total, and are registered with ETH_LLC_SUPPORT enabled. Final caller replays close **14/14 supplemental goals and all 77 selected properties**. All eight From locations validate. Eva proves 18 of 24 caller assertions directly and WP closes six others. No Dead selected property is counted.

Attachment rejects only a NULL interface. A valid writable interface receives the exact callback and opaque parameter, and both fields become initialized. NULL callbacks and NULL parameters are accepted; opaque parameters may be one-past pointers. Detachment clears and initializes both fields, including when their old contents were unwritten, and supports repeated clearing. No callback is invoked, no pointee validity/initialization or extra separation is required, and unrelated interface fields are outside the frame.

The caller controls exercise NULL errors, two compatible callback symbols, NULL callback/parameter values, one-past opaque data, repeated stores/clears, arbitrary uint32 sentinels and interface identifiers, and unwritten unrelated driver and opaque objects. **They run with library entry enabled and do not assume initialized program globals.** The selected functions read no globals. Initial startup-entry caller runs had all-green property tables but union-model warnings referencing unrelated Ethernet initialization. They were rejected; a library-entry probe and the final full replays remove those warnings without changing input values, target C, or installed models.

The proof runner now enables ETH_LLC_SUPPORT specifically for core/ethernet.c, so these checks exercise the registration bodies. Other core/IP profile choices are unchanged, and the override is covered by a regression test. The annotation-token checker recognizes the corresponding feature guard only when both branches contain exactly one ACSL comment. Negative controls retain executable statements, declarations and unknown-feature guards. The first run stopped at this token check before any proof; the guarded annotation change is now checked explicitly rather than bypassing source equivalence.

When LLC is disabled, both functions return ERROR_NOT_IMPLEMENTED with no memory writes or argument preconditions. That separate profile passes **4/4 independent fallback goals and 96 ASan/UBSan native calls**, including NULL and one-past interfaces. These constant-return checks have reviewed no-direct-RTE exceptions and are not extra production successes. Enabled and disabled native preprocessing comparisons preserve the original C statements. Native caller type checks use the enabled layout.

The two enabled contracts have two requirements, twelve postconditions, eight From statements and four complete/disjoint behaviors. Two guarded disabled contracts add one constant-result postcondition and one From statement each. Both branches terminate and do not exit. Public header candidates were removed because NetInterface is incomplete at that inclusion point; declarations remain unchanged and generated interfaces carry the selected definition contracts. No body hints or assumed callback effects were added.

Final independent and caller logs have no incompatible-cast, union, implicit-separation or unsupported function-validity warning. Stable input hashes, 30 policy tests, 17 report/token-gate tests, ten feature tests and eight runner tests pass. Supplemental native/fallback runs have matching final production hashes; the formal library-entry change does not change native C. Other proof checkpoints remain historical and source-bound; enabling this profile does not recertify other Ethernet functions.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/llc-callbacks-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_llc_callbacks_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_llc_callbacks_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_llc_callbacks_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_llc_callbacks_disabled.py --run FRESH --out FRESH_DISABLED
~~~
