# MQTT-SN short-topic predicate

[Evidence](mqtt-sn-short-topic-results.json), [annotation patch](mqtt-sn-short-topic-annotations.patch).

**mqttSnClientIsShortTopicName passes all 19 scheduled independent WP goals**, including its exact functional postconditions. The caller passes 9/9 supplemental goals and 47/48 selected properties; only the From clause remains Unknown. The ordinary registry entry remains unreviewed because full-contract dependency acceptance is open. Eva proves nine of twelve caller assertions; WP closes three, with no selected Dead properties.

The contract establishes termination, no memory writes, a normalized boolean result, and TRUE exactly when the NUL-terminated input has length two and contains neither `#` nor `+`. For a two-byte name it also states the equivalent explicit checks on both characters. The input must be a readable string with bytes initialized through the first terminator. No limit on otherwise valid string length or restriction to ASCII/UTF-8 is added. High-byte octets are accepted if neither forbidden wildcard occurs. NULL is not a valid input. Read-only storage and unwritten bytes after the terminator are allowed.

These proofs use the existing local string model, its strlen/strchr axioms and external libc declarations, including generated default termination/no-exit clauses. They do not prove libc implementations. No model or library-contract change is made.

The dependency diagnostic is reproducible. The existing strlen declaration permits dependencies on `s[0..]`; From consequently reports all remaining allocated bytes, including unread suffix storage. The target's narrower dependency stops at the terminator. Matched callers use the same two symbolic octets in 1..127 and NUL at offset two: a three-byte allocation validates the target From clause, while a four-byte allocation with its last byte unwritten yields Unknown. This finite control isolates conservative model dependencies; it is not a universal dependency proof or evidence that the actual function reads the suffix. The original caller's suffix-uninitialized assertions all validate, and its tighter contract is retained.

Native ASan/UBSan checks execute **2163206 actual calls**. They exhaust all 256x256 first-two-octet pairs, including early NUL, at eight offsets with four full buffer patterns; 64009 pairs satisfy the exact acceptance test. Complete input frames are checked. Lengths 0..256 are exercised with 256 nonzero fill patterns, then with separately allocated exact length+1 buffers. Five actual static-const cases include high-byte acceptance and wildcard rejection. One strict native caller check, token/preprocessing equality, stable hashes, 31 policy and twelve feature tests pass. No production executable or installed-model changes.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-sn-short-topic-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_sn_short_topic_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_sn_short_topic_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_mqtt_sn_short_topic_dependency_control.py --run FRESH --out FRESH_DEPENDENCY_CONTROL
python3 proof/frama-c/codebase/verify_mqtt_sn_short_topic_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_mqtt_sn_short_topic_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
