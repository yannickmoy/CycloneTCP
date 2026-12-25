# NTS client field functions

[Evidence](nts-fields-results.json), [annotation patch](nts-fields-annotations.patch).

Five functions pass **63/63 independent WP goals** and are registered: ntsClientSetTimeout, ntsClientBindToInterface, ntsClientRegisterTlsInitCallback and ntsClientRegisterRandCallback each pass 13; ntsClientGetKissCode passes 11. Caller replays close **26/26 supplemental goals** and **153/153 selected properties**, with no Dead properties. All fourteen From clauses validate. Eva proves 35 of 39 caller assertions directly and WP closes four more.

Setters return ERROR_INVALID_PARAMETER for NULL contexts; otherwise they store and initialize exactly the selected field and return NO_ERROR. Timeout retains the full uint32 domain. Interface pointers may be NULL, live or one-past, with no pointee access. Both callbacks may be NULL or compatible function pointers, and registration never invokes them. No valid_function restriction or external callback-effect assumption is needed. The getter returns zero for NULL and otherwise returns the exact initialized uint32 kissCode without writes. Other context fields may remain unwritten.

Native ASan/UBSan checks execute **791552 actual calls**: 393216 each for timeout/getter over three 65536-value uint32 partitions and NULL companions, 2048 interface calls, and 1536 per callback setter over 256 context patterns and NULL/two matching callback pointers. Complete context objects and interface pointees are compared; callback invocation counters remain zero. Formal callers additionally leave destination and unrelated state uninitialized. This evidence concerns field access and pointer storage.

Stable input hashes, executable-token/native-preprocessing equality, five strict native caller checks, 31 policy tests and twelve feature tests pass. NTS client support is enabled in the compiled profile. The actual functions have no callees. No body hints, installed-model changes or executable C changes were required, and no selected proof reports incompatible-cast, union or implicit memory-model hypotheses. Default initialization filtering is retained.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nts-fields-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nts_fields_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nts_fields_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_nts_fields_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nts_fields_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
