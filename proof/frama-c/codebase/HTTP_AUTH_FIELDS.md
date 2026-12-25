# HTTP client authentication state setters

[Evidence](http-auth-fields-results.json), [annotation patch](http-auth-fields-annotations.patch).

httpClientRegisterRandCallback passes **13/13 independent WP goals** and httpClientSetAllowedAuthModes passes **33/33**, 46 total. Both are registered. Caller replays close **13/13 supplemental goals and all 106 selected properties**, with no Dead properties. All nine From locations validate. Eva proves 23 of 27 caller assertions directly and WP closes four more.

The callback setter accepts NULL callback values and arbitrary compatible function pointers, stores and initializes only randCallback, and returns NO_ERROR. NULL context returns ERROR_INVALID_PARAMETER. The callback is never invoked; no valid-function or random-number-quality assumption is introduced.

The mode setter accepts every uint32 bit pattern. It stores allowedModes exactly. It selects HTTP_AUTH_MODE_BASIC only when the input equals that single mode and username[0] is nonzero; otherwise it preserves the prior selection, including its initialization state. A mask containing multiple modes does not trigger that assignment. Only username[0] must be initialized, and only for a non-NULL context with input equal to Basic. Non-Basic calls permit an entirely unwritten username; no NUL-terminated username or initialized password is required. NULL context is an error without a memory access.

The proof profile now explicitly enables HTTP_CLIENT_BASIC_AUTH_SUPPORT and HTTP_CLIENT_DIGEST_AUTH_SUPPORT for http/http_client.c; the derived HTTP_CLIENT_AUTH_SUPPORT macro is left to the header. A feature regression test checks this. Earlier proof records retain their historical profiles and are not implicitly recertified. Disabled fallback branches remain specified but are not counted as new proofs.

The first independent run passed 42 goals, but caller selection preservation and one From location remained open. The caller's nonzero-char/non-Basic tests were nonconvex intervals, which introduced an apparent SELF dependency. Separate less-than/greater-than/equal call sites retain all values and remove that imprecision. A redundant, independently proved conditional global frame states that selectedMode may change only on the exact selecting branch; this exposes preservation across modular calls despite the union of complete-behavior frames. The original behavior-specific From and effect guarantees remain. Final independent goals increase to 46; no requirements were strengthened and no production C statement changed.

Native ASan/UBSan checks execute **1576960 actual calls**, compare complete context objects, cover three uint32 partitions of 65536 modes, four representative first bytes, all 256 first-byte representations for Basic with five prior selections, and NULL-context companion calls. Callback storage covers 256 object-byte patterns and NULL/two real function addresses; an invocation counter stays zero. Formal caller checks additionally cover initially unwritten destination fields and full uint32 enum values.

Stable input hashes, executable-token and native-preprocessing equality, strict native caller checks, 30 policy tests, twelve feature tests, eight runner tests and seventeen verifier tests pass. No callee or installed-model changes were needed. The generic alignment/function-pointer RTE support notices concern no selected indirect call or packed access.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/http-auth-fields-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_http_auth_fields_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_http_auth_fields_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_http_auth_fields_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_http_auth_fields_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
