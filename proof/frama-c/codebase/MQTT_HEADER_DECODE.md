# MQTT fixed-header decoding

[Evidence](mqtt-header-decode-results.json), [annotation patch](mqtt-header-decode-annotations.patch).

**mqttDeserializeHeader remains unproved at46/77 independent goals, with31/54 runtime checks Valid.** The four loop-bound/variant obligations pass. Runtime validity, initialization, signed-shift automation and packed/byte frame obligations remain open. No complete memory-safety, functional or dependency contract is claimed.

This investigation adds only a loop bound, loop frame, decreasing variant and matching termination candidates. The original broad function effects remain unreviewed; no runtime precondition, functional postcondition, dependency relation, separation requirement or cursor cap was invented to obtain a certificate. In particular, output aliasing and partial error effects need explicit treatment in any later full specification.

A direct-call counterexample sets the cursor toSIZE_MAX and the input length to0. The unsigned n+1 check wraps to0, execution reaches header access, and ASan reports a one-byte read immediately before the allocated buffer. The actual packet-processing caller sets packetPos to0 before calling this routine; this diagnostic does not establish packet-path reachability or production exploitability. No executable fix was applied.

Errors do not roll back outputs. Once the first header byte is available, type, DUP, QoS and RETAIN are written before length decoding; the remaining-length accumulator is initialized and may be partially updated before an error. A fourth continuation bit returns ERROR_INVALID_SYNTAX before adding that fourth digit. Overlong encodings that terminate within four length bytes are accepted. With cursor and accumulator aliased, truncated input0x3D,0x81 returns ERROR_INVALID_LENGTH with the shared value changed from0to1. A proof control validates those actual effects and rejects the false claim that the cursor stays0.

The explicit actual-body Eva caller validates **2,748 selected properties**, comprising56target properties and2,692caller properties, including1,412assertions. It partitions the first byte into all256 values while retaining all256 values for each of the following four bytes and the full size_t input-length domain. Those main calls use cursor0, allocated five-byte input and separate output objects. Additional callers cover all128 minimal two-byte terminating prefixes with advertised lengthSIZE_MAX, read-only truncated-error cursor, cursor/accumulator alias error and a read-only SIZE_MAX-1 NULL-buffer early error. This validates the stated caller RTE and assertions, not arbitrary cursors or unrestricted heaps, and is not an independent or complete combined contract certificate. There is no From proof.

ASan/UBSan pass **1,128,707 actual calls**. A byte-level oracle re-reads input after each output store and preserves store order, including overlapping scalar outputs, accumulator/cursor alias and byte-view input aliases. Tests include every pair of input octets in repeated patterns, seven lengths includingSIZE_MAX, two packed offsets, exact consumed-prefix allocations, full-width early errors, partial updates and syntax failures. The separate intentional cursor-wrap probe fails as expected and is not counted among passing calls. No helper stubs or replacement decoder implementation are linked.

The initial baseline had one unknown flag relation. First-byte partitioning closed it; enumerating all128 values of the minimal terminating byte closed the remaining caller equality without dropping any input values. All final selected Eva properties are Valid, with no selected Unknown or Dead properties. Native caller types, source/preprocessing equality, frozen input checks,31 policy tests and15 feature tests pass. No executable C, library model or proof axiom changed; the reviewed flag remains false.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/mqtt-header-decode-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 1 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_mqtt_header_decode_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_mqtt_header_decode_native.py --run FRESH --out FRESH_NATIVE
~~~

The first command remains unproved. The context driver explicitly performs Eva-only RTE/caller validation and never treats an empty WP schedule as proof.
