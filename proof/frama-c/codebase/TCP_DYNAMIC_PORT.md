# TCP ephemeral-port bounds

tcpGetDynamicPort closes **119/119 independent goals**, including 40 runtime checks, with the actual range and word helpers unfolded. The actual bit helper closes **118/118** and port lookup **28/28**. This proves termination, inclusive ephemeral-port bounds, initialized generator state and bounded memory writes. Production sources remain unchanged.

The memory contract requires initialized generator state and entropy, initialized socket types, and initialized local ports only for stream sockets. It imposes no blanket separation and permits unused context fields to remain unwritten. A universal available-port postcondition is not claimed.

The full caller closes **36/36** supplementary goals: 196 Valid, 19 Dead and one deliberate false assertion, with three genuine assertions and four validated dependency clauses. This context initializes every local-port field. The independent contract and native partial contexts preserve conditional initialization.

The original modular proof remains **42/43**, and its generator set **169/170**, on return-value initialization. Its full caller closes 45/45 but retains a missing indirect dependency. The revised return dependency includes state and entropy because they affect loop-control branches. Header placeholders and contracts of unfolded helpers are omitted only in the proof view; no statement contracts or new assumptions replace their bodies.

**196,610 selections and 3,145,728 lookup checks** pass ASan/UBSan, with complete context frames, 1,114,112 collisions and 56 wraparounds. Expected selection uses an independent cyclic table scan and the actual generator on a cloned context. These tests establish no randomness-quality or security-strength property and do not replace a universal availability proof.

The first parsed-call audit expected one bit-call site; inlining retains two branches, including the unreachable full-width range branch. The corrected audit passes and the failure is retained. The first standalone bit replay timed out on one assertion. A complete **118/118** replay succeeds at unchanged limits with SMT before the existing split tactic; both attempts are retained. Three strict callers, parsed-body/token/preprocessing audits, a rejected false post, stable input hashes, pinned tools and 31 policy/15 feature tests pass. The 5/15 Qed baseline and all failed attempts remain available. Standard-runner integration is still open.

The complete SMT-first helper replay argv, strategy and input hashes are under out-tcp-dynamic-port-next/helper-smt-first. Replay that saved command with fresh report/session paths after the main driver when needed.

[Evidence](tcp-dynamic-port-results.json); [candidate and replay patch](tcp-dynamic-port-proof.patch).

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_tcp_dynamic_port.py --run proof/frama-c/codebase/out-net-mac-third --scope bounds --implementation inlined --context initialized --out FRESH_PROOF
python3 proof/frama-c/codebase/verify_tcp_dynamic_port_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
