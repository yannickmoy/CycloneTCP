# MQTT keep-alive timing

The inactive/disabled scope closes **38/38 independent goals** and **9/9 full caller goals**. General keep-alive remains open: **153/169** with actual helper bodies, or **159/175** when recording the sampled time in a ghost variable. The latter includes **73/83 runtime goals**. Sixteen obligations remain: ten packed-header memory checks, one wire postcondition and five frame conditions. The function remains **unreviewed**.

The inactive contract requires readable, initialized state. It requires the interval only for IDLE or PACKET_SENT, and excludes a nonzero interval in those states. It permits read-only contexts and uninitialized unused fields. The refined caller validates all 30 preconditions, ten assertions and one dependency; its abstract state ranges cover the unsigned 32-bit representations outside the two active states. The earlier conditional full-range caller also passes, with 21 preconditions and seven assertions.

The enabled candidate requires initialized timestamp and clock state, writable output fields and two header bytes, and initialized old output values for its exact preservation postconditions. These are explicit proof-scope restrictions: native checks also exercise safe nonexpired read-only calls and uninitialized outputs outside this stronger general candidate.

An enabled call either preserves the prior state and output values, or enters `MQTT_CLIENT_STATE_SENDING_PACKET` with pointer `buffer+3`, length two, position zero and bytes `C0 00`. The pending packet type, saved timestamp and other fields are preserved. The ordinary modular proof is **66/68**; clock-result initialization and the state helper's whole-context requirement remain open. Inlining the actual clock, PINGREQ formatter, header serializer and state helper removes those modular gaps. The five specialized header loop invariants are all proved.

The sampled-time view adds a **ghost-only record of the actual local clock sample** immediately after `osGetSystemTime`. Its sample-initialization, expired and pending postconditions all pass within the candidate proof. They express the decision using the 32-bit wrapped deadline and signed difference, relative to that captured sample. They do not assume that a volatile clock keeps its entry value or establish clock accuracy/asynchronous timing behavior. The remaining memory obligations still prevent a complete certificate. Native preprocessing removes the ghost annotations and leaves production C unchanged.

A smaller full replay of eight enabled and three inactive calls passes **35/35 goals**, all **110 preconditions** and **43 assertions**. Seven target dependencies validate; the constant-return `from nothing` clause remains Unknown. The ghost sampling dependency validates. Larger 48-enabled-case caller attempts and their exact outcomes remain in the evidence record; smaller fixtures use the same target/model views, compared byte-for-byte after normalizing paths.

**2,493,440 native calls** pass with the original MQTT and no-RTOS clock bodies: 2,097,152 interval/timing calls, 393,216 state-partition calls, 1,792 partially initialized cases and 1,280 read-only calls. Every 16-bit interval is checked across four states and eight deadline-relative offsets, including wraparound and both sides of the signed half-range boundary. An unsigned arithmetic oracle checks the comparison independently. Exact output/frame checks and ASan/UBSan pass. These are overlapping groups of single-threaded native calls, not an asynchronous clock proof or a claim that every fixture satisfies the stronger enabled candidate.

Nine strict caller compilations, eight negative controls and two positive guards pass. Removing the inactive guard makes clock exclusion fail; removing the ghost assignment makes correct capture fail. False result, wire, always-send and inverted timing claims are rejected. A clause-order control parse error and a missing-import caller-build error are preserved alongside their corrected fresh replays. Parsed-body, token and native-preprocessing audits pass; hashes are stable; policy31/features15 pass. Production C/H, registry and installed models are unchanged.

[Evidence and schedules](mqtt-keepalive-results.json), [inactive candidate](mqtt-keepalive-inactive-second-proof.patch), [sampled-time candidate](mqtt-keepalive-observed-first-proof.patch), [isolated clock declaration edit](mqtt-keepalive-clock-body.patch).

~~~sh
python3 proof/frama-c/codebase/verify_mqtt_keepalive_inactive_refined.py --run proof/frama-c/codebase/out-mqtt-keepalive-baseline --out FRESH_INACTIVE
python3 proof/frama-c/codebase/verify_mqtt_keepalive_observed.py --run proof/frama-c/codebase/out-mqtt-keepalive-baseline --implementation inlined --out FRESH_OBSERVED
python3 proof/frama-c/codebase/verify_mqtt_keepalive_observed_callers.py --run proof/frama-c/codebase/out-mqtt-keepalive-baseline --implementation inlined --candidate FRESH_OBSERVED --out FRESH_CALLER
python3 proof/frama-c/codebase/verify_mqtt_keepalive_native.py --run proof/frama-c/codebase/out-mqtt-keepalive-baseline --out FRESH_NATIVE
~~~
