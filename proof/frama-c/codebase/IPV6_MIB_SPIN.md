# IPv6 router-advertisement MIB spin-lock setter

[Evidence](ipv6-mib-spin-results.json), [annotation patch](ipv6-mib-spin-annotations.patch).

ipMibSetIpv6RouterAdvertSpinLock is checked in both feature configurations. With IPv6 enabled it passes **14/14 independent WP goals**, including3 runtime checks, but packed MibVariant union warnings leave unrestricted independent acceptance false. Its constructed disjoint caller passes **11/11 supplemental goals,48 Valid properties and10 assertions**. The actual mibTestAndIncSpinLock helper passes **20/20 goals**, including12 runtime checks, and all four target/helper From clauses validate. This specific full-signed32 caller is accepted; arbitrary union reinterpretation/aliases are not certified.

With IPv6 disabled the actual body returns ERROR_WRITE_FAILED and never reads its arguments. It passes **2/2 independent goals,2/2 caller goals and11 Valid properties**, including its single From clause. The explicit no-direct-RTE exception applies to this constant-return branch only. NULL value pointers, uninitialized local values, all signed32 commit flags and arbitrary ignored lengths are admitted. This disabled profile is independently accepted and does not stand in for the enabled behavior.

Matching contracts appear in both declaration and definition, with feature directives inside the ACSL comments. Actual preprocessing confirms both branches and unchanged executable tokens; no token-checker exception or implementation change was needed. Enabled preconditions require only the input integer member and counter initialization; mismatch or zero commit preserves the counter. Nonzero commits update matching counters, wrapping INT32_MAX and normalizing negative values according to the existing patched helper. That helper's body and contract were not changed here.

ASan/UBSan pass **1,310,918 calls**:1,048,773 enabled and262,145 disabled. Enabled tests cover65536 repeated-halfword signed patterns, matching/complement inputs, zero/positive/negative commit values, packed offsets0/1/3, seven signed boundaries, fresh integer-only input, and complete module/input byte frames with an independent int64 oracle. The exact original module-global definition is compiled and its source hash pinned; unrelated descriptor tables are omitted from this native translation unit. Disabled tests cover NULL and unaligned ignored values, extreme lengths, signed commit patterns, unchanged buffers and a fresh uninitialized value. Positive/negative proof controls validate the genuine outcome and reject a deliberately false one in each feature configuration.

The automatic baseline yields21 Valid/7 Unknown enabled properties and6 Valid disabled properties. Final native caller type checking, native preprocessing equality in both profiles, frozen input checks,31 policy tests and14 feature tests pass. No paths stop through an invalid precondition. The registry remains unreviewed because the enabled unrestricted union proof is open. Earlier results in the same source remain bound to their own historical hashes.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv6-mib-spin-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv6_mib_spin_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ipv6_mib_spin_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ipv6_mib_spin_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_ipv6_mib_spin_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ipv6_mib_spin_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_ipv6_mib_spin_disabled.py --run FRESH --out FRESH_DISABLED
~~~
