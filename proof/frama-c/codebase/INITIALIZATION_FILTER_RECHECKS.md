# Initialization filter follow-up checks

[Evidence](initialization-filter-rechecks-results.json).

Disabling WP's aggressive initialization-hypothesis filter closed the echo event selector's initialization postconditions. Four earlier functions were rechecked under their existing contracts and profiles, without code/model changes or inlining:

| Function | Passed / scheduled | Remaining goals |
| --- | --- | --- |
| mqttSnClientProcessWillTopicResp | 64 / 65 | Scalar parser return-value initialization |
| mqttSnClientProcessWillMsgResp | 64 / 65 | Scalar parser return-value initialization |
| lldpSetReinitDelay | 32 / 34 | Management return-value initialization; wrong-value frame |
| lldpSetTxDelay | 32 / 34 | Management return-value initialization; wrong-value frame |

The MQTT-SN output-initialization postconditions now pass (the earlier modular attempts passed 63/65 each). This does not resolve initialization of the local scalar assigned from the parser call. The LLDP gaps are unchanged. Every complete scheduled goal and exact open identifier is retained, along with before/after hashes and commands. These diagnostic results do not promote any target or replace their earlier actual-body records.

Replay the same profiles from CycloneTCP into fresh output directories:

~~~sh
python3 proof/frama-c/codebase/verify_initialization_filter_rechecks.py mqtt --out FRESH_MQTT
python3 proof/frama-c/codebase/verify_initialization_filter_rechecks.py lldp --out FRESH_LLDP
~~~

The driver reads the preserved baseline command manifests; their source files are re-read and current inputs are hashed. A later source change therefore creates new evidence rather than reproducing the original source-bound result automatically.
