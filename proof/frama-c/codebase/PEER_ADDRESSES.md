# MQTT-SN gateway and TFTP peer-address copies

[Evidence](peer-addresses-results.json), [annotation patch](peer-addresses-annotations.patch).

**mqttSnClientSetGateway remains at 18/19 independent goals; tftpClientConnect at 28/29.** Each retains `success_ensures_4`, initialization of the copied whole IpAddr. Typed emits its explicit union-model warning. Qed-only obligations show copied initialization maps and the following port store, with the whole-aggregate initialization conclusion unresolved. Region aborts in existing signed-byte string logic. Neither function is registered as proved.

Each caller passes eight of nine supplemental goals. Exact self-copy is still Unknown, leaving 226 Valid, two Unknown and four Partially proven selected properties across both callers. The partial termination/exit rows depend on those open assertions; they are not counted as complete proofs. All nine From locations validate. Of 34 caller assertions, Eva validates 28 directly; WP closes four more and leaves two self-copy checks open. Caller results also retain union-model warnings.

The contracts preserve actual error guards. Either NULL argument returns ERROR_INVALID_PARAMETER without reading or writing either object, allowing unused unwritten/one-past alternatives. TFTP additionally reads initialized state when both arguments are non-NULL and returns ERROR_WRONG_STATE for every nonzero state without reading the source address or writing the context. That path allows a read-only context and one-past source. Successful calls require writable destination address/port and a readable initialized source; they promise the original aggregate value, exact port, initialized output and field-only frames.

Exact self-copy is retained. Other source/destination address objects must be separate, reflecting C's aggregate-copy overlap rule; partial overlap is not legitimized. No blanket context/source separation was introduced, and no length restriction of 4 or 16 was invented: the implementation copies every size_t length value, including SIZE_MAX. Every uint16 port is allowed. The recorded dual-stack profile has a 24-byte IpAddr (eight-byte length plus sixteen-byte union) without padding; TFTP state uses the full unsigned 32-bit representation. Other feature/machine profiles are not certified by this run.

ASan/UBSan tests pass **1769486 actual calls**: 786439 MQTT-SN calls and 983047 TFTP calls. For each setter, all 65536 port values are exercised over three size_t high partitions and separate/exact-self input, followed by another self-copy with complemented port (786432 calls). Seven additional controls cover NULL, unwritten and one-past unused arguments plus actual read-only context/source storage. TFTP adds 196607 nonzero state patterns with an unread one-past source and one actual read-only wrong-state context. Exact length/all sixteen address bytes and complete frames outside the address/port writes are checked, with separate sources preserved. Padding inside an aggregate write is unconstrained. These finite controls do not settle the formal union model.

Two strict native caller checks, token/preprocessing equality, stable hashes, 31 policy tests and twelve feature tests pass. No executable C, installed model, helper contract or proof axiom changed. The selected functions make no helper calls.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/peer-addresses-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_peer_addresses_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_peer_addresses_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_peer_addresses_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_peer_addresses_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
