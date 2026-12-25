# IPv4 subnet predicates

[Evidence](ipv4-subnet-predicates-results.json), [annotation patch](ipv4-subnet-predicates-annotations.patch).

ipv4IsOnLink passes **27/27 independent goals** and ipv4IsBroadcastAddr **41/41**. Both are registered. Caller replays close **22/22** supplemental goals and **131/131** selected properties, with no Dead properties. All three From locations validate. Eva proves sixteen of twenty caller assertions directly; WP closes the remaining four.

On-link detection returns TRUE exactly when a non-INVALID entry matches the address under its subnet mask. Broadcast detection accepts the all-ones global broadcast address without touching the interface, including NULL and one-past pointers. For any other address it requires a non-INVALID matching subnet entry, a mask other than all ones, and all host bits set. A /32 entry alone does not make its address a directed broadcast.

Both predicates admit full uint32 state/key/address/mask values. TENTATIVE and unnamed non-invalid states participate according to the actual implementation. Masks need not be contiguous. Only reached states require initialization, with address/mask fields needed only for reached non-invalid entries. Entries after the first successful match may be unwritten. The default reviewed configuration has one address slot; no other capacity is certified by these runs. No object is written.

Four loop invariants and two decreasing variants establish exact values and termination. ipv4IsOnSubnet is a macro, so its actual field reads and bit operations are included in these proofs; there are no assumed helper contracts. Cyclic public headers carry source-contract notes and --contract-interfaces imports the full contracts after structure definitions.

Native ASan/UBSan checks execute **6291458 actual calls**: 3145728 on-link and 3145730 broadcast checks. Each covers three uint32 mask partitions, four states, four key constructions and 256 complete object-byte patterns. A numeric per-bit oracle checks subnet equality, required host bits and the presence of a host field independently of the implementation's compound masks. Full interface frames pass. Broadcast adds explicit NULL and one-past interface calls. Formal callers additionally demonstrate uninitialized inactive fields and unrelated storage.

Two strict native caller checks, token/native-preprocessing equality, stable input hashes, 31 policy tests and twelve feature tests pass. Production C and installed models are unchanged. No selected incompatible-cast, union or implicit memory-model hypothesis warning appears.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv4-subnet-predicates-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv4_subnet_predicates_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ipv4_subnet_predicates_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_ipv4_subnet_predicates_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ipv4_subnet_predicates_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
