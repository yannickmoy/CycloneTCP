# IPv6 common-prefix length investigation

[Evidence](ipv6-common-prefix-results.json), [annotation patch](ipv6-common-prefix-annotations.patch).

**Unresolved; no accepted independent or combined proof.** Typed schedules 65 independent goals but fails during simplification with Out of memory followed by allocation failure during minor GC; no complete goal report is exported. Typed also warns that the IPv6 union accesses may be unsound. The supplemental caller exports 21/22 valid goals and 102 Valid / 1 Unknown selected properties, with no selected Dead properties, but retains those union warnings. Its remaining goal is `typed_ipv6GetCommonPrefixLength_ensures_first_difference`. These counts are diagnostic, not accepted evidence of a complete proof.

A same-contract Region comparison exits 1 before exporting a schedule: the installed local string axiomatic header attempts to load an int without region. The previous registry entry used Bytes; it was replaced with an unreviewed Typed investigation entry. Installed Bytes model defects are already documented elsewhere in this project, so Bytes was not adopted as a workaround. No installed model was changed.

The candidate contract says the result is in 0..128, all earlier network-order bits agree, and the next bit differs unless all 128 bits agree. Only bytes reached before and including the first differing byte need be initialized. Both addresses must be readable, and read-only aliases including exact self-aliasing are permitted. No helper is called. Loop invariants describe the equal byte prefix and then the equal bit prefix of the differing byte; the ten existing checked shift assertions are retained.

The sole From location validates. Eva proves three of six caller assertions directly; supplemental WP closes the remaining caller assertions, while the target first-difference postcondition remains Unknown. The caller covers all uint8 values independently at all sixteen positions, self-aliasing, and a first-bit mismatch with an unwritten suffix.

Native ASan/UBSan checks execute **1048832 actual calls**: all 65536 byte pairs at every one of sixteen positions, varied initialized prefixes/suffixes, and 256 self-alias patterns. A numeric-division bit oracle checks the exact result; complete input frames pass. One strict native caller check, token/native-preprocessing equality, stable hashes, 31 policy tests and twelve feature tests pass. Production C and installed models remain unchanged. These controls do not replace the missing formal proof.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv6-common-prefix-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv6_common_prefix_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ipv6_common_prefix_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_ipv6_common_prefix_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ipv6_common_prefix_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
