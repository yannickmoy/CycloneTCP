# BSD multicast-interface length-check stubs

[Evidence](bsd-multicast-interface-stubs-results.json), [annotation patch](bsd-multicast-interface-stubs-annotations.patch).

socketSetIpMulticastIfOption and socketSetIpv6MulticastIfOption each pass **25/25 independent goals**, including one return-initialization check. All eight target From clauses pass. The actual errno helper passes four goals and its From clause passes in both caller profiles.

These functions contain no interface-selection implementation. With a sufficient signed length, they return SOCKET_SUCCESS and write nothing. Short buffers return SOCKET_ERROR and store EFAULT only when socket is non-NULL. optval is never read. The new contract replaces an unbounded generated placeholder with one guarded requirement: a non-NULL socket must be writable on the short-buffer path. Success needs no writable socket and neither path needs a valid or initialized optval. Separate fits, short-NULL and short-live behaviors retain those cases without adding separation requirements.

Each caller passes eight supplemental goals and 47 selected properties, including all fifteen assertions. Eva validates fourteen assertions; WP discharges errno preservation. Callers cover NULL sockets/inputs, uninitialized address input, unused one-past socket/address success values, full signed lengths and arbitrary saved errno. An explicit success postcondition preserves errno when the socket is readable and that field was initialized. Its guard leaves unused NULL/one-past arguments permitted and also covers read-only sockets.

The first run passed 24/24 independent goals per function, but each caller retained one errno-preservation goal (6/7). A focused Qed print showed the combined behavior frame leaving the successful call's errno value unconstrained. Adding the checked guarded preservation postcondition closes both callers without changing the domain or executable code. First inputs and the diagnostic driver/output are retained; all second-pass checks use unchanged frozen inputs.

ASan/UBSan execute 26134 calls, 13067 per function: 256 object patterns, NULL/live socket handles for seven signed lengths, unused one-past handles on success, NULL/live/one-past address pointers, three live socket positions, read-only socket/address success controls, complete Socket/address frames, and two minimally initialized calls. Assertions are required at compilation. These finite controls do not exhaust all heaps or aliases.

The accepted x86_64 profile enables IPv4/IPv6, uses sizeof(IN_ADDR)==4 and signed int32 lengths, and the default empty BSD_SOCKET_SET_ERRNO hook. The helper and ten custom-hook controls are rechecked, and the proof header rejects that nonempty hook. Disabled feature paths and custom errno hooks are outside the theorem. Frozen runs pass two strict native caller checks, token/preprocessing equality, input hashes, 31 policy tests and twelve feature tests. No installed model, new axiom or assumed replacement helper changed.

Original logs retain unreviewed_target. Subsequent review changes only the selected registry reviewed flags from false to true; source and proof settings are checked unchanged, including the original registry hash. The acceptance decision remains separate from those immutable proof logs.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/bsd-multicast-interface-stubs-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_bsd_multicast_interface_stubs_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_bsd_multicast_interface_stubs_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_bsd_multicast_interface_stubs_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_bsd_multicast_interface_stubs_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_bsd_multicast_interface_stubs_helpers.py --run FRESH --out FRESH_HELPERS
~~~
