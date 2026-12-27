# Seed-wrapper arguments and memory effects

netSeedRand closes **63/63 general wrapper goals**, including 15 runtime checks, under the initializer specification. General callee closure remains open: the exact reused initializer is 147/161. Its actual bit helper is 118/118; fresh no-RTOS lock helpers close 12/12. Typed union qualifications remain.

The wrapper accepts full size_t lengths and requires only min(length,16) readable seed bytes. It preserves legitimate overlapping buffers without a separation requirement. A checked loop invariant preserves EUI-64 byte initialization and closes the original 60/61 proof gap. The contract specifies result classification, bounded writes, output initialization, counter update and termination.

The **invalid-argument scope closes 59/59** independently: NULL context, NULL seed or zero length return ERROR_INVALID_PARAMETER without writes, including unused one-past arguments. A checked exclusion establishes that original copy, lock and initializer calls cannot execute. Its reachable caller closes **4/4**, with 30 Valid, 223 Dead and one deliberate false assertion; five genuine assertions and one dependency clause validate. An earlier overbroad caller selection also attempted unreachable initializer obligations and remains recorded at 71/76.

The full general caller closes **70/70**, with 370 Valid and one deliberately false assertion, eleven genuine assertions and eight dependency clauses. This context does not replace the missing initializer proof.

**219,650 native wrapper calls** pass ASan/UBSan: 23,040 success and 196,610 invalid calls, including 13,824 overlapping-buffer cases and 4,626 counter wraps. Another 23,040 actual initializer calls provide the delegation reference. Tests preserve sequential alias semantics and compare complete context/interface/buffer frames, including SIZE_MAX lengths with bounded prefixes, readonly storage and unused one-past arguments. No bodies are omitted or trapped.

Five strict callers, exact helper-reuse/body/token/preprocessing audits, two rejected false posts, stable hashes, pinned tools and 31 policy/15 feature tests pass. Production sources, installed models, policy and target registry are unchanged. No randomness-quality or security-strength claim is made.

[Evidence](net-seed-rand-results.json); [candidate and replay patch](net-seed-rand-proof.patch).

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_net_seed_rand.py --run proof/frama-c/codebase/out-net-mac-third --initializer-run proof/frama-c/codebase/out-net-init-rand-next/general-first --scope general --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_net_seed_rand.py --run proof/frama-c/codebase/out-net-mac-third --initializer-run proof/frama-c/codebase/out-net-init-rand-next/general-first --scope invalid --out FRESH_INVALID
python3 proof/frama-c/codebase/verify_net_seed_rand_native.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_NATIVE
~~~
