# MQTT-SN fixed-size formatting

SEARCHGW, REGACK, PUBACK, PUBREC, PUBREL and PUBCOMP remain **unreviewed**. Their legacy registry entries used the disqualified Bytes model; all six are now marked unreviewed with Typed after frozen runs finish. Actual Header/swap Typed diagnostics retain independent packed-storage, initialization, copy and frame obligations. Production C/H and installed models are unchanged.

| Formatter | Independent | Runtime checks | Combined | Caller assertions |
| --- | --- | --- | --- | --- |
| SearchGw | 69/80 | 39/41 | 4/4 | {"Valid": 7} |
| RegAck | 76/96 | 42/47 | 7/10 | {"Valid": 9} |
| PubAck | 76/96 | 42/47 | 7/10 | {"Valid": 9} |
| PubRec | 69/83 | 39/42 | 5/6 | {"Valid": 7} |
| PubRel | 69/83 | 39/42 | 5/6 | {"Valid": 7} |
| PubComp | 69/83 | 39/42 | 5/6 | {"Valid": 7} |

Each candidate requires only a writable message. Incoming buffer, length and position may be uninitialized. Contracts specify exact header length/type, payload bytes, final terminator, initialization and write range. SEARCHGW has total length 3, REGACK/PUBACK length 7 and PUBREC/PUBREL/PUBCOMP length 4. Message position and all bytes outside the exact range remain framed out. All six caller requirements, forty-six caller assertions and eighteen From rows validate. Contextual success does not replace independent proofs; successful goals remain conditional on unresolved obligations and memory/library assumptions, including skipped alignment checks.

SEARCHGW writes zero into its radius byte regardless of the supplied radius parameter. Its source contains searchGw->radius = 0. The contract, dependency clause and native oracle describe that existing behavior; no executable correction is made. REGACK/PUBACK serialize topic and message IDs in big-endian order and truncate returnCode to uint8_t. The other three formatters serialize a big-endian message ID. Scalar callers retain the complete uint8_t radius and uint16_t identifier domains; acknowledgement callers choose the full uint32_t range before casting to the native four-byte MqttSnReturnCode enum, rather than restricting values to named enumerators.

The enabled MQTT-SN client profile uses C11, x86_64 little-endian packing and a 1024-byte message maximum. Actual Header and swap bodies are inlined with declaration and definition contracts removed. The memmove library specification remains an explicit assumption. Native preprocessing and executable tokens match original sources. Existing payload-initialized body assertions remain proof obligations; no new body assertions are used in primary runs. Target declaration/definition contracts match, exactly one Typed option is used and helper definitions are not duplicated.

Thirty controls and twelve strict baseline/final caller compilations meet expected outcomes. False and wrong-result postconditions remain unproved. Entry message validity proves under its requirement and fails when that requirement is removed. Three effect guards per function prove the ordinary-header memmove count (1, 5 or 2), exclude the extended-header memmove and exclude extended-header field writes. Ordinary memmove, payload stores, header stores, terminator and length writes remain reachable.

Native ASan/UBSan tests pass 1,315,584 original-source cases: SEARCHGW 256; REGACK and PUBACK 264,448 each; PUBREC, PUBREL and PUBCOMP 262,144 each. Tests cover every radius byte, all uint16 message IDs under four patterns, complementary topic IDs, paired 32-bit return-code encodings and nine return-code boundary values including high-bit values. Independent wire construction and complete message/canary comparisons validate output and frames with arbitrary initial metadata. Coverage is paired, not every Cartesian combination; O2 source-case counts are not guaranteed runtime calls. Actual helpers are linked without replacements or ignored unresolved symbols.

The automatic baseline reports one proved function (SEARCHGW) and five unproved functions under legacy Bytes settings. Neither baseline success nor the old reviewed flags are accepted. Registry changes affect only reviewed/model fields for these six entries; strategy, helper units and inline settings are preserved, with before/after hashes and entries retained.

All frozen manifests match. Proof-policy tests: 31 passed. Feature tests: 15 passed. Six annotation-only patches and two maintained replay drivers accompany the evidence; none is adopted into production contracts.

[Evidence and unresolved goals](mqtt-sn-fixed-format-results.json). Replay with verify_mqtt_sn_fixed_format.py and verify_mqtt_sn_fixed_format_native.py. Raw artifacts: out-mqtt-sn-fixed-format-next and out-mqtt-sn-fixed-format-baseline.
