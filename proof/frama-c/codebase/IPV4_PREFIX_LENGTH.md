# IPv4 prefix length

[Evidence](ipv4-prefix-length-results.json), [annotation patch](ipv4-prefix-length-annotations.patch).

ipv4GetPrefixLength passes **24/24 independent goals** and is registered. Caller replays close **13/13** supplemental goals and **33/33** selected properties, with no Dead properties. The target and swapInt32 From clauses both validate. Eva proves twelve of fourteen caller assertions directly; WP closes the two quantified bit checks.

The result lies in 0..32, every preceding network-order bit is one, and the next bit is zero unless the result is 32. These clauses determine the exact count of leading ones for every uint32 mask. Noncontiguous masks remain valid inputs: for example, 255.0.255.255 returns 8. This does not classify the mask as a valid contiguous subnet mask.

Three loop invariants retain bounds, the endian-converted entry value and the scanned one-bit prefix; a decreasing variant proves termination. The actual Common/cpu_endian.c swapInt32 body is included in Eva and independently rechecked with **2/2 goals**. Its scoped no-direct-RTE exception is inherited and reviewed: unsigned masks and fixed in-range shifts only. No helper contract was changed or left assumed, and the helper is not counted as a new production proof. No source body or installed model was changed.

Native ASan/UBSan checks execute **204833 actual calls**: three uint32 word partitions, all 33 contiguous prefix lengths, and 256 trailing patterns at every first-zero position. A numeric byte-by-byte oracle checks the result independently of the implementation's word mask/shift loop. Constant and noncontiguous controls accompany the full uint32 formal caller. One strict native caller check, token/native-preprocessing equality, stable target/helper input hashes, 31 policy tests and twelve feature tests pass. No selected incompatible-cast, union or implicit memory-model hypothesis warning appears.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ipv4-prefix-length-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ipv4_prefix_length_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ipv4_prefix_length_dependencies.py --run FRESH --out FRESH_FROM
python3 proof/frama-c/codebase/verify_ipv4_prefix_length_helpers.py --run FRESH --out FRESH_HELPER
python3 proof/frama-c/codebase/verify_ipv4_prefix_length_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ipv4_prefix_length_native_contexts.py --run FRESH --out FRESH_TYPES
~~~
