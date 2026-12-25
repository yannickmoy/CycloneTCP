# SNTP timeout and retransmission

[Evidence](sntp-timeout-results.json), [annotation patch](sntp-timeout-annotations.patch).

**sntpClientCheckTimeout passes 34/34 actual-body goals**, after removing only the clock declaration contract and inlining its pinned implementation. The actual clock separately passes **2/2** goals. Ordinary modular verification remains **36/37**: `typed_sntpClientCheckTimeout_assert_rte_initialization` is unresolved at the clock-result use. The ordinary registry entry remains unreviewed.

The caller passes **11/11** supplemental goals and **67/67** selected properties, with no selected Dead properties. All three target From locations and the clock's From location validate. Eva proves seven of eleven caller assertions; WP closes four.

The contract establishes safety, termination and writes limited to state/retransmitTimeout. The result is ERROR_TIMEOUT, ERROR_WOULD_BLOCK or NO_ERROR. On NO_ERROR, state becomes SENDING and initialized, and retransmitTimeout becomes `min((2 * old_interval) % 2^32, SNTP_CLIENT_MAX_RETRANSMIT_TIMEOUT)`. On errors, retransmitTimeout and the previous state's value (if initialized) and initialization status are preserved. An initially unwritten state remains allowed. Requirements are writable context and initialized startTime, timeout, retransmitStartTime, retransmitTimeout and systemTicks. Each time field retains its full uint32 domain; no cap or half-range precondition is added. Requiring all four timing fields covers both possible deadline branches under the volatile-clock model. No exact deadline predicate against the clock at function exit is claimed.

The selected profile uses the actual non-RTOS branch and pinned clock with identity tick conversion; the RTOS fallback's different final error behavior and other clock backends are not certified. No new clock axiom or separation requirement is added. The body replay checks token equality, absence of the inlined callee contract/call, and native preprocessing equality. Configuration/interfaces/commands/clock view are explicitly included in before/after hashes. The caller varies all four time inputs and ticks independently, first with state unwritten and then with a full-width state value, preserving unrelated socket metadata.

Native ASan/UBSan checks execute **5242880 actual calls** using five uint32 retransmit-interval partitions, including both sides of 2^31, four overall and four retransmission deadline offsets, zero/MAX/repeated-word ticks, 256 full context patterns and opaque full-width states. A uint64 oracle checks overall-timeout priority, signed-comparison boundaries, exact modulo doubling before the cap, and complete context/global-tick frames. The 2^31 boundary can wrap doubling to zero before the cap; the contract describes that existing full-width behavior. The first native replay covered three partitions (3145728 calls); the final native-only expansion adds explicit wrap-seam partitions, with the original driver archived. Production source/contracts and formal profiles were unchanged by that expansion.

One strict native caller check, token/preprocessing equality, stable input hashes, 31 policy and twelve feature tests pass. No executable C or installed-model changes. Native checks are single-threaded and do not replace the ordinary modular goal.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/sntp-timeout-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_sntp_timeout_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_sntp_timeout_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_sntp_timeout_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_sntp_timeout_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_sntp_timeout_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_sntp_timeout_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
