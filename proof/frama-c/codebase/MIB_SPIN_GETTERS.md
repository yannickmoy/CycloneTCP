# MIB spin-counter getters

[Evidence](mib-spin-getters-results.json), [annotation patch](mib-spin-getters-annotations.patch).

Five getters each pass **7/7 independent WP goals**, including two runtime/initialization checks: ipMibGetIpAddressSpinLock, ipMibGetIpv6RouterAdvertSpinLock, snmpUsmMibGetUserSpinLock, snmpVacmMibGetViewSpinLock and snmpMibGetSnmpSetSerialNo. Packed MibVariant union warnings leave unrestricted independent acceptance false. Each constructed disjoint caller passes **6/6 supplemental goals,29 Valid properties and7 assertions**. All **ten target From clauses** validate. These five specific full-signed32 caller contexts are accepted; arbitrary mixed-member representations and aliases remain formally open.

Each enabled getter copies the actual module counter into value->integer and returns NO_ERROR. The contract requires only that integer member to be writable and the counter initialized, relaxing the earlier whole-union validity requirement for four getters. It introduces no separation requirement. Output initialization and precise dependencies are explicit. Matching contracts are newly added to four previously unannotated header declarations; the IPv6 declaration/definition carries matching feature branches. No helper call is involved.

**valueLen is ignored and left untouched**, including when NULL or pointing to uninitialized storage. The object/OID pointers and OID length are also ignored. Callers verify fresh integer output, unwritten union tail, unchanged source counter, an unwritten length object, and an initialized length left at SIZE_MAX. The guarantee describes the actual implementation; it does not claim that a size output is populated.

With IPv6 disabled, ipMibGetIpv6RouterAdvertSpinLock returns ERROR_OBJECT_NOT_FOUND without reading or writing its arguments. It passes **2/2 independent goals,2/2 caller goals and10 Valid properties**, including one From clause. NULL output pointers and fresh uninitialized value/length objects are admitted. The constant-return branch has an explicit no-direct-RTE exception and is independently accepted; enabled union proofs remain a separate scope.

ASan/UBSan pass **2,556,120 calls**:458,795 per enabled getter (2,293,975 total) and262,145 disabled calls. Enabled cases cover65536 repeated-halfword signed patterns at packed offsets0/1/3, NULL/nonnull ignored length pointers, seven signed boundaries, fresh integer-only output, and65536 exact source-counter aliases per function. Complete module/output byte frames match direct byte-copy oracles. Each native translation unit compiles the exact original module-global definition with its source hash pinned, omitting unrelated descriptor tables. Finite alias tests do not establish the missing universal union theorem. The disabled tests cover NULL/uninitialized/unaligned ignored outputs, extreme lengths and unchanged buffers.

Positive/negative proof controls validate the genuine outcome and reject a deliberately false output in all six configurations, with no preceding invalid precondition. Native caller type checks, executable-token and native-preprocessing equality, frozen input checks,31 policy tests and14 feature tests pass. Automatic baselines are retained: four getters18 Valid/4 Unknown and the IPv6 getter9 Valid/3 Unknown. An initial preparation stop at an unannotated header declaration and a runner exit before the selection file existed are recorded; no target proof ran in that failed attempt. Final preparation inserts declarations without disturbing neighboring setter contracts. No executable C, model or axiom changed. All five enabled registry entries remain unreviewed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mib-spin-getters-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mib_spin_getters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mib_spin_getters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mib_spin_getters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mib_spin_getters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_mib_spin_getters_disabled.py --run FRESH --out FRESH_DISABLED
~~~
