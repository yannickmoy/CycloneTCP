# BSD byte setters

[Evidence](bsd-byte-setters-results.json), [annotation patch](bsd-byte-setters-annotations.patch).

Each of the six setters passes **28/28 independent goals**, including four runtime/initialization checks. All 24 target From clauses pass. The actual errno helper passes four goals and its From clause passes in every caller profile.

For sufficient signed lengths, the supplied signed value is converted to the unsigned byte field. The ToS/traffic-class implementations mask with 0xFF; the other four assign directly to uint8 fields. The contracts prove the same exact uint8 projection for the full signed int32 input domain, including negative values. Short buffers return SOCKET_ERROR and store EFAULT while preserving the previous field. Guarded field/errno preservation allows those fields to start uninitialized where the original domain permits. The original valid objects, initialized input and separation requirements remain; no network-context or old-field initialization requirement was added.

Each full-domain caller passes twelve supplemental goals and 60 selected properties, including all fourteen assertions. Eva validates eleven assertions and WP discharges the remaining three. Initial short-buffer controls preserve an uninitialized output field, and socket.netContext remains uninitialized throughout. Combined checks remain distinct from the independent contract proofs.

ASan/UBSan execute 2064396 calls, 344066 per function: 4096 seeds in four signed input partitions including INT_MIN/INT_MAX, three object/input positions, seven signed lengths, all 256 object/old-field patterns, complete Socket/input frames per call, and two minimally initialized calls with const input. Expected byte values use signed int64 modulo arithmetic. These finite controls do not exhaust the input domains.

The accepted x86_64 profile enables IPv4/IPv6, uses signed int32 input/lengths, the selected no-RTOS configuration and the default empty BSD_SOCKET_SET_ERRNO hook. The actual helper and ten custom-hook native controls are rechecked, and the proof header rejects that nonempty hook. Disabled feature paths and custom errno hooks are outside the theorem. Frozen runs pass six strict native caller checks, token/preprocessing equality, input hashes, 31 policy tests and twelve feature tests. No executable C, installed model, new axiom or assumed replacement helper changed.

The original logs retain the runner status unreviewed_target. Subsequent review changes only the selected registry reviewed flags from false to true; source and proof settings are checked unchanged, including the original registry hash. The acceptance decision remains separate from those immutable proof logs.

| Function | Field | Feature guard |
| --- | --- | --- |
| socketSetIpTosOption | tos | IPV4_SUPPORT == ENABLED |
| socketSetIpTtlOption | ttl | IPV4_SUPPORT == ENABLED |
| socketSetIpMulticastTtlOption | multicastTtl | IPV4_SUPPORT == ENABLED |
| socketSetIpv6TrafficClassOption | tos | IPV6_SUPPORT == ENABLED |
| socketSetIpv6UnicastHopsOption | ttl | IPV6_SUPPORT == ENABLED |
| socketSetIpv6MulticastHopsOption | multicastTtl | IPV6_SUPPORT == ENABLED |

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-byte-setters-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_byte_setters_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_byte_setters_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_byte_setters_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_byte_setters_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_byte_setters_helpers.py --run FRESH --out FRESH_HELPERS
~~~
