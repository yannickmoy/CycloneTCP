# Initializer memory effects and termination

netInitRand remains open at **147/161 independent goals**, including **68/71 runtime checks**. The fourteen gaps concern copy/set byte casts, initialization facts, frame preservation and a dependent promoted-shift guard. Typed union and cast qualifications remain. The actual bit helper closes **118/118**.

The contract permits unwritten prior state bytes and unused metadata. It requires the counter, ten seed bytes, interface pointer and first EUI-64 bytes to initialize, plus writable state storage. It specifies the modulo-65536 counter update, initialized output state, bounded writes and termination. A readonly interface is allowed; no blanket separation is imposed. All four loops and original copy/set calls remain.

The full caller closes **29/29** supplementary goals with **249 Valid and one deliberate false assertion**, including six genuine assertions and four dependency clauses. It initializes only fields read and retains the full counter/input-byte ranges. This context proof carries the model qualifications and does not replace the missing independent proof. Region aborts in existing string logic before producing a report.

**12,293 native calls** pass ASan/UBSan, including 4,100 counter wraps and 6,144 pairs with identical read inputs but different old state and unused metadata. Checks cover exact counter updates, output agreement, complete context/interface frames, partial inputs and readonly interface storage. Actual production and libc bodies remain, without omitted definitions or traps. No randomness-quality or security-strength claim is made.

Two strict callers, parsed-body/loop/helper and token/preprocessing audits, a rejected false post, stable hashes, pinned tools and 31 policy/15 feature tests pass. Production sources, installed models, policy and target registry are unchanged. The 36/79 Qed baseline is diagnostic.

[Evidence](net-init-rand-results.json); [candidate and replay patch](net-init-rand-proof.patch).

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_net_init_rand.py --run proof/frama-c/codebase/out-net-mac-third --scope general --out FRESH_PROOF
python3 proof/frama-c/codebase/verify_net_init_rand_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
