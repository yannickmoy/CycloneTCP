# Client timeout predicates

[Evidence](client-timeout-results.json), [annotation patch](client-timeout-annotations.patch).

**Five functions pass 60/60 actual-body goals:** httpClientCheckTimeout, ftpClientCheckTimeout, smtpClientCheckTimeout, modbusClientCheckTimeout and mqttClientCheckTimeout each pass 12/12 after removing only the clock declaration contract and inlining its pinned implementation. The actual clock separately passes two goals in each of five feature profiles (ten checks of one helper). Ordinary modular verification remains **70/75**, with `typed_<function>_assert_rte_initialization` open for each clock result. Their ordinary registry entries remain unreviewed.

Each caller passes **6/6** supplemental goals and **35/35** selected properties: totals **30** and **175**, with no selected Dead properties. All five target From clauses and the clock From clause in every caller validate. Eva proves fifteen of 25 caller assertions; WP closes ten.

The contracts establish runtime safety, termination, no memory writes, and ERROR_TIMEOUT or ERROR_WOULD_BLOCK as the result. Contexts need only be readable, with initialized start/timestamp and timeout fields; systemTicks must be initialized. Unrelated fields may remain unwritten and actual read-only contexts are permitted. MQTT reads startTime and settings.timeout; the other four read timestamp and timeout. Full uint32 values are retained, including zero/MAX timeout and values on both sides of the signed half-range boundary. No new separation or clock axiom is added. An exact relationship to a volatile clock's value at function exit is not claimed.

All five selected profiles compile and exercise the actual NET_RTOS_SUPPORT-disabled comparison branch. The enabled RTOS branch returns a constant timeout and is not included in the meaningful proof/native totals. Its declaration/definition fallback contract is kept separately; no other OS backend or concurrency guarantee is certified. The proof uses the pinned no-RTOS clock with host branches disabled, identity conversion and the established addressable systemTicks setting. Body replay checks token equality, absence of the removed clock contract/call, and native preprocessing equality. Generated configurations/interfaces/commands and clock views are included in stable hashes.

Native ASan/UBSan checks execute **15728660 actual calls** (3145732 per function). They cover three uint32 start partitions, timeout patterns zero/MAX/low/repeated-word, sampled clock offsets 0/MAX/2^31-1/2^31 from the modulo deadline, 256 full context patterns, and four actual static-const cases per function. A uint64 modulo/sign-threshold oracle checks exact results and complete context/global-clock frames. This verifies the implementation's wraparound signed comparison; it does not interpret every full-width timeout as an unambiguous wall-clock duration. Five strict native caller checks, token/preprocessing equality, stable hashes, 31 policy and twelve feature tests pass. No executable C or installed-model changes.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/client-timeout-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_client_timeout_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_client_timeout_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_client_timeout_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_client_timeout_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_client_timeout_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_client_timeout_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
