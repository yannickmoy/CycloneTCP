# Multicast value decoders and scope extraction

Follow-up to [IPV6_MAC.md](IPV6_MAC.md). [Evidence index](multicast-decoders-results.json), [annotation patch](multicast-decoders-annotations.patch), [finite-domain strategies](strategies/multicast_decode.c), [context replay driver](verify_multicast_decode_context.py).

All four actual bodies are registered as `proved`: **41/41 independent goals**, **42 Valid combined target properties** (excluding From), **10 Valid target caller requirements**, **four Valid From clauses**, and **22 Valid positive controls**.

| Function | Independent goals | Combined target properties | Target caller requirements | Controls |
| --- | ---: | ---: | ---: | ---: |
| `igmpDecodeFloatingPointValue` | 11/11 | 11 Valid | None required | 5 Valid |
| `mldDecodeFloatingPointValue8` | 11/11 | 11 Valid | None required | 5 Valid |
| `mldDecodeFloatingPointValue16` | 11/11 | 11 Valid | None required | 5 Valid |
| `ipv6GetMulticastAddrScope` | 8/8 | 9 Valid | 10 Valid | 7 Valid |

The decoders prove the exact implicit-leading-bit/mantissa/exponent calculation and its range: 128..31,744 for the eight-bit functions, and 32,768..8,387,584 for the sixteen-bit function. They always decode the floating representation, including inputs whose highest bit is clear; they do not themselves choose the protocol's linear-code interpretation. Every input representation is retained. The highest bit is ignored. The contexts include arbitrary codes and zero, lower-half maximum, upper-half minimum and maximum controls.

Scope extraction requires only readable initialized byte 1. It returns that byte's low nibble, translating reserved value 15 to global scope 14; the result lies in 0..14. It does not check the multicast address class. The first and final address bytes remain unwritten in the context. Zero, global and both low/high flag patterns carrying reserved scope 15 are checked. Storage is never changed, and returned values depend only on byte 1 and its address/control inputs.

The first SMT-only run leaves four goals per decoder and the scope range bound unresolved. The existing `HexBounds` tactic closes the scope bound. A more complicated exponent/mantissa strategy hits its wall-clock timeout and is retained only as a diagnostic. The accepted decoder strategies use WP's built-in `Wp.range` tactic over all 256 or 65,536 possible input values, including the two out-of-range proof branches required by the tactic. Qed checks all generated cases: 1,032 leaves for each eight-bit decoder's four hard goals and 262,152 for the sixteen-bit decoder. These are internal proof steps, not additional independent-goal counts. No domains are narrowed and no axioms or unproved lemmas are introduced. Replay scripts are retained; this is WP/tactic/solver evidence, not an external certificate check.

The ordinary saved-Eva replay retains one Unknown exact-value postcondition per decoder, despite the independent proof. Frama-C 33 does not restore custom strategy registration from an Eva save. The versioned driver therefore runs Eva, From and WP in one process. It closes the remaining goal for each decoder (**three supplemental goals total**) and verifies all 54 selected target/wrapper properties as Valid. The raw saved-state outcomes remain in the evidence index. Scope extraction closes in the ordinary combined run.

Two negative controls call the eight- and sixteen-bit decoders with zero: each proves the true nonzero result and rejects a deliberately false zero-result assertion. These expected failures are separate from the positive totals. Each positive context exercises actual decoder bodies; there are no production callees or assumed effects. Standard nondeterministic interval built-ins supply the harness inputs.

Native preprocessing matches the saved pre-annotation sources, input hashes stayed frozen, and no executable C changed. The 29 policy tests and nine feature tests pass. The profile uses x86_64 with 32-bit promoted integers and enables the relevant IPv4/IPv6/IGMP/MLD bodies; other machine/feature profiles and generic unsupported WP guards are excluded. The 180-second whole-function budget accommodates the finite 16-bit case proof; the per-prover budget is not increased. Other functions' historical proofs are not recertified. IPv4/IPv6 multicast-to-MAC output proofs, source-list duplicate comparison and the IGMP router-shift defect remain open.

Replay the independent/ordinary context batch from the CycloneTCP root:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/multicast-decoders-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 180 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_multicast_decode_context.py --run FRESH --out FRESH_CONTEXT
```

Exact dependency, diagnostic and negative-control commands are indexed above.
