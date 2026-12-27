# UDP ephemeral-port bounds

udpGetDynamicPort closes **121/121 wrapper goals**, including 40 runtime checks, with actual range/word bodies unfolded and the port-lookup contract. The actual bit helper closes **118/118**. General callee closure remains open: port lookup is **52/53**, with the known unsupported function-pointer predicate at a stored-pointer/NULL comparison. No pointer check or active callback case is removed.

The candidate contract proves inclusive ephemeral-port bounds, termination, initialized generator state and writes confined to its 36 state bytes. It allows inactive socket/callback ports and unrelated context fields to remain unwritten, while requiring initialized type/callback fields and guarded active ports. It imposes no blanket separation. A universal available-port postcondition is not claimed.

The full caller closes **50/50** supplementary goals: 218 Valid, 29 Dead and one deliberate false assertion, with three genuine assertions and five dependency clauses. All port fields initialize in this context, and callback slots hold NULL or a compatible real function address. Callback bodies are not invoked. This contextual closure does not resolve the general lookup model gap documented in [UDP port lookup](UDP_PORT.md).

**262,146 selections and 9,437,184 lookup checks** pass ASan/UBSan with complete context frames, 2,490,368 collisions and 136 wraparounds. The reference independently scans both tables and uses the actual generator on a clone. A callback invocation guard is never reached. No selected production helper is omitted or replaced. Finite tests establish no randomness-quality or security-strength claim.

Two strict callers, parsed-body/token/preprocessing audits, a rejected false post, stable hashes, pinned tools and 31 policy/15 feature tests pass. Production sources, installed models, policy and target registry are unchanged. The 5/17 Qed baseline is diagnostic.

[Evidence](udp-dynamic-port-results.json); [candidate and replay patch](udp-dynamic-port-proof.patch).

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_udp_dynamic_port.py --run proof/frama-c/codebase/out-net-mac-third --scope bounds --implementation inlined --context initialized --out FRESH_PROOF
python3 proof/frama-c/codebase/verify_udp_dynamic_port_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
