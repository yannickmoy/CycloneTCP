# MAC and EUI-64 address getters

`netGetMacAddr` and `netGetEui64` remain generally unproved. Each source baseline passes **8/19** goals. Their production contracts and executable C are unchanged.

Annotation-only views check invalid arguments and successful copies when the original context's interface count is zero. With the actual `nicGetLogicalInterface` body inlined, each getter passes **86/87**, including **all 30 generated runtime-safety goals** and exact output-byte postconditions. Whole-output initialization after the packed structure assignment remains open. Typed union warnings remain visible. Native preprocessing and executable tokens match production for both net and NIC units.

The active scope requires readable initialized context-pointer/count and source-address fields, a readable context, a writable output, and exact self-copy or disjoint source/output objects. The output must be separate from the original interface's context-pointer field, which is reread for unlock. It may overlap the context's count field: lookup reads zero first, then the copy overwrites that count. No general guarantee for arbitrary context-pointer clobbering is claimed. Parent fields and unused MAC fields need not be initialized. NULL/error paths retain unread/unwritten arguments, one-past pointers and read-only global outputs. The actual `MAC_UNSPECIFIED_ADDR` is linked; `-wp-alias-vars MAC_UNSPECIFIED_ADDR` avoids implicit separation assumptions.

Ten scoped caller variants pass **750/750 WP goals**, **46 genuine assertions**, and **18 From clauses**. Selected properties are **862 Valid, 306 Dead and ten deliberately false Invalid/unreachable assertions**. Caller/builtin preconditions are **186 Valid and eight Dead residual-loop rows**. Two named false success postconditions remain unproved, 0/1 each. Twelve actual no-RTOS lock/mutex goals are reused only after exact source and profile-header hash/content matching with the MAC-setter checkpoint.

**623,114 ASan/UBSan calls** pass, 311,557 per getter. A bytewise traversal oracle covers all 64 three-node parent graphs including cycles, eight zero/nonzero address masks, five bounds, three roots and sixteen byte patterns, with disjoint and root-field output destinations. Additional calls cover all 65,536 initial source byte pairs with a read-only zero-count context, 256 output/context-count aliases per getter, complete interface/context/output frames, and NULL, unused one-past and read-only-global arguments. The maintained replay uses typed output union members. These are finite native checks, not a general traversal proof. Ten exact caller files also pass strict native type checks.

The enabled general traversal remains subject to the previously recorded [logical-interface proof gaps](NIC_LOGICAL.md). Baseline Eva cannot validate its quantified reachability requirements or external memcmp relation and reports an invalid/unreachable `nicLogicalZero` assertion on a possible comparison branch; this is retained as a model/analysis limitation, not reported as a C defect. The zero-count scope never performs that comparison.

The **31 proof-policy and 15 feature tests** pass. [Evidence](net-address-getters-results.json) binds configurations, source hashes, commands, results, controls and helper composition; [patch](net-address-getters-proof.patch) contains the replay drivers.

Replay from `CycloneTCP`, using `PROFILE=proof/frama-c/codebase/out-net-mac-third` for pinned settings and fresh output directories:

~~~sh
python3 proof/frama-c/codebase/verify_net_address_getters_zero.py --run PROFILE --out FRESH_ZERO
python3 proof/frama-c/codebase/verify_net_address_getters_context.py --run PROFILE --proof-run FRESH_ZERO --out FRESH_CALLERS
python3 proof/frama-c/codebase/verify_net_address_getters_native.py --run PROFILE --out FRESH_NATIVE
~~~

The first command exits nonzero for the two initialization obligations. No general target is registered as reviewed.
