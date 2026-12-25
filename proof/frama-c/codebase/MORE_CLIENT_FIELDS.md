# Client interface stores and SMTP scalar fields

[Evidence](more-client-fields-results.json), [annotation patch](more-client-fields-annotations.patch).

Seven previously unreviewed functions now pass **89/89 independent WP goals** and are registered. HTTP, FTP, SMTP, Syslog and WebSocket interface binders each pass 13 goals; smtpClientSetTimeout passes 13 and smtpClientGetReplyCode 11. Caller replays close **34/34 supplemental goals** and **209/209 selected properties**, with no Dead properties. All twenty From clauses validate. Eva proves 47 of 51 caller assertions directly and WP closes four more.

Each interface binder accepts NULL, live or one-past interface pointers and stores the exact pointer without dereferencing it. NULL context returns ERROR_INVALID_PARAMETER without writes. A successful call initializes only the selected field, preserving the rest of the context. The SMTP timeout setter stores every uint32 value, including zero and UINT32_MAX. The reply-code getter returns zero for NULL and otherwise returns the exact initialized uint32 field without writes. Formal callers leave unrelated state, socket fields and interface pointees unwritten.

Native ASan/UBSan checks execute **796672 actual calls**. Each of five interface binders has 2048 calls covering 256 context patterns, four pointer choices and paired NULL-context calls. Each SMTP scalar function has 393216 calls over three 65536-value uint32 partitions and paired NULL contexts. Complete context objects and interface pointees are compared, including padding. Seven strict native caller checks, token/native-preprocessing equality, stable hashes, 31 policy tests and twelve feature tests pass.

The WebSocket declaration/definition parameter is named webSocket, and its matching annotations use that name. HTTP runs with the existing enabled Basic/Digest feature profile. All five profiles parse and compile with enabled target implementations. There are no helper calls, callbacks, body proof hints, installed-model changes or executable C changes. Default initialization filtering is retained for these targets. No selected proof reports incompatible-cast, union or implicit memory-model hypotheses.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/more-client-fields-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_more_client_fields_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_more_client_fields_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_more_client_fields_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_more_client_fields_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
