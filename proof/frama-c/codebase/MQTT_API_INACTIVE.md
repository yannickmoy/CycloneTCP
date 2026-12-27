# MQTT API invalid and inactive states

The four general operations remain **unreviewed**. Independent proofs close for invalid arguments and inactive states, with no writes and the specified error return. Production C/H and the registry are unchanged.

| Function | Independent | Runtime checks | Combined caller replay | Caller preconditions / assertions | From |
| --- | ---: | ---: | ---: | ---: | ---: |
| Subscribe | 122/122 | 33/33 | 29/29 | 30 / 50 | 2 Valid |
| Unsubscribe | 112/112 | 30/30 | 28/28 | 30 / 50 | 2 Valid |
| Ping | 115/115 | 30/30 | 29/29 | 26 / 48 | 2 Valid |
| PublishEx | 406/406 | 128/128 | 54/54 | 147 / 89 | 5 Valid |

Subscribe, Unsubscribe and Ping exclude states 3, 4, 6, 8 and 9 when parameters are valid. PublishEx also excludes state 5. All remaining unsigned 32-bit state values occur in abstract caller interval partitions. Invalid arguments return `ERROR_INVALID_PARAMETER`; valid arguments in these inactive states return `ERROR_NOT_CONNECTED`. State and outputs remain unchanged. The contracts admit read-only objects and partially initialized contexts. Topic and payload bytes are not read or required initialized.

PublishEx checks parameter fields in order. Seven guarded requirements cover only the fields read, pointer-value validity, and state. A nonnull payload does not require an initialized payload length. The payload pointer predicate uses a `const char *` cast for Eva; independent WP also proves the actual void-pointer comparison. These contracts are scoped candidates, not claimed weakest general API requirements.

Each target has three proved loop invariants and a checked decreasing variant. All original branches remain in source and parsed output. Forty-seven checked false assertions immediately before formatter, network, clock and state helper calls prove those effects unreachable in this scope. No connected-operation behavior is certified.

The initial Subscribe/Unsubscribe/Ping proofs closed 121/121, 111/111 and 114/114. Adding a redundant state-preservation postcondition closed one extra goal each. Whole caller conjunctions still left state relations unresolved. Splitting the assertions, with unchanged target views and executable caller tokens, closes them. PublishEx initially closed 404/406; explicit guarded pointer-validity predicates close the two remaining checks. An intermediate void-pointer predicate left eleven caller preconditions Unknown; the final cast resolves those. All earlier attempts are retained.

Thirty-nine native source fixtures pass with the original C, ASan/UBSan, static read-only contexts and no helper replacements. Each binary contains one state case. O3/LTO may eliminate target calls; these counts describe source fixtures, not retained runtime calls. Earlier larger binaries could not link because unreachable helper references remained, and are preserved as failed attempts.

Twelve strict caller compilations pass. Twenty-four proof control jobs validate false-post rejection, positive and removed scope guards, rejected zero variants, effect exclusion and pointer guards. Scope controls precede loop invariants. Exact schedules, source tokens, preprocessing, parsed bodies, header/definition agreement and frozen inputs pass audit. Policy tests: 31 passed. Feature tests: 15 passed.

[Evidence and failed attempts](mqtt-api-inactive-results.json), candidate patches: [Subscribe](mqtt-api-inactive-Subscribe-proof.patch), [Unsubscribe](mqtt-api-inactive-Unsubscribe-proof.patch), [Ping](mqtt-api-inactive-Ping-proof.patch), [PublishEx](mqtt-api-inactive-PublishEx-proof.patch). Seven `verify_mqtt_*api*.py` replay drivers are listed with hashes in the evidence; use `--help` and fresh output directories. Raw outputs are under `out-mqtt-api-inactive-next` and the four baseline timeouts under `out-mqtt-api-inactive-baseline`.
