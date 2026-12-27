# MQTT Publish, Task and ProcessEvents

The general operations remain **unreviewed**. These candidates prove invalid-argument and inactive-state behavior with actual helper bodies included. Production C/H and the registry are unchanged.

| Function | Independent actual bodies | Runtime checks | Combined caller replay | Caller preconditions / assertions | From |
| --- | ---: | ---: | ---: | ---: | ---: |
| Publish | 510/510 | 191/191 | 54/54 | 80 / 121 | 4 Valid |
| Task | 228/228 | 94/94 | 15/15 | 30 / 81 | 2 Valid |
| ProcessEvents | 138/138 | 67/67 | 15/15 | 28 / 77 | 1 Valid |

Publish rejects NULL context/topic and NULL message with nonzero length. Otherwise the proof excludes states 3, 4, 5, 6, 8 and 9 and establishes `ERROR_NOT_CONNECTED`, no writes and state preservation. Four guarded requirements cover pointer values and state. Topic and message bytes need not be initialized or readable; QoS, retain and length range over their full scalar domains. PublishEx's actual body, three checked loop invariants and decreasing variant are included.

Task returns `ERROR_INVALID_PARAMETER` for NULL context. With readable initialized state outside 3, 4, 6 and 8, Task and ProcessEvents return `NO_ERROR` without writes. ProcessEvents itself has no NULL-argument check. Read-only and partially initialized contexts are admitted, and timeout ranges over all unsigned 32-bit values. The proof includes actual ProcessEvents and CheckKeepAlive bodies for Task, and CheckKeepAlive for ProcessEvents. All remaining state values are covered by abstract interval callers.

The modular Publish proof closes 109/109 relative to the separately proved scoped PublishEx contract. Modular Task remains 22/23 and ProcessEvents 98/99 on helper return initialization. Their combined caller results are 10/10 and 14/14, but those do not replace independent closure. The actual-body proofs above resolve these gaps.

The first ProcessEvents candidate missed its deprecated declaration in `mqtt_client.h`. Frama-C retained that declaration's old `terminates false` clause: the apparent 134/134 independent result did **not** certify termination, and 14 caller termination obligations failed. The corrected view updates all three declarations and closes 138/138 plus 15/15. Conflicting-declaration attempts and diagnostic output remain in the evidence.

The baseline Publish result was 2/2 but rejected for missing runtime-check coverage. Task and ProcessEvents baselines timed out. These outcomes are preserved separately from the scoped proofs.

Thirty-three native source fixtures pass with original sources, ASan/UBSan and no helper replacements. O3/LTO may eliminate calls for the static state fixtures; these are not retained runtime call counts. Six strict caller compilations, seventeen proof control jobs, parsed inlining/declaration audits, source token/preprocessing comparisons and frozen-input checks pass. Policy tests: 31 passed. Feature tests: 15 passed. Formatter, transport and clock branches remain present and are proved unreachable only within the stated scopes.

[Evidence and failed attempts](mqtt-api-wrappers-results.json), candidate patches: [Publish](mqtt-api-wrappers-Publish-proof.patch), [Task](mqtt-api-wrappers-Task-proof.patch), [ProcessEvents](mqtt-api-wrappers-ProcessEvents-proof.patch). Replay drivers: `verify_mqtt_api_wrappers.py`, `verify_mqtt_api_wrappers_refined.py`, `verify_mqtt_api_wrappers_native.py`; use `--help` and fresh output directories. Raw outputs: `out-mqtt-api-wrappers-next` and `out-mqtt-api-wrappers-baseline`.
