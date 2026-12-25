# IP prefix dispatcher

[Evidence](ip-prefix-dispatch-results.json), [annotation patch](ip-prefix-dispatch-annotations.patch).

**ipCompPrefix remains open: 41/42 independent modular goals**, including fifteen runtime/initialization checks. The remaining goal is `typed_ipCompPrefix_assert_rte_initialization_7`: the printed obligation lacks an initialization fact for the result after comparator calls. Typed also warns about union accesses; the green goals do not establish sound union coverage.

The contract covers runtime safety, termination, no writes, Boolean results, zero/oversized prefixes and unsupported or mismatched address families. It does not claim complete bit-prefix equivalence. Both IPv4 and IPv6 are enabled; full size_t lengths, arbitrary address values and self aliases remain allowed. IPv4 words must be initialized because argument evaluation reads them even for oversized lengths. IPv6 requires only the bytes actually consumed by a valid positive prefix. Zero/oversized IPv6 lengths and invalid family tags permit unwritten payloads. No separation requirement was added.

The IPv6 helper's former unconditional whole-address initialization requirement was replaced by guarded prefix-byte requirements; zero/oversized helper calls also permit NULL. New Boolean/zero/oversized posts are checked against its actual body. Its old reviewed Bytes registry flag is cleared for this changed contract; historical artifacts remain intact. No installed model or executable C changed.

Actual callee checks pass **95/99 goals**: IPv4 48/48, swapInt32 2/2, IPv6 45/49. Four IPv6 obligations concern memcmp's readable/initialized byte view of union storage. The existing external memcmp specification and generated termination/no-exit clauses remain assumptions; libc implementation correctness is not proved. The swap helper's no-direct-RTE exception is reviewed: unsigned masks and fixed valid shifts.

The first expanded-IPv6 attempt passed 563/568 goals, with return initialization plus four memcmp byte-view obligations open. Its split helper check passed 164/168. An additional both-comparator expansion aborts before exporting goals with Wp NormAtLabels LabelError. Region aborts while loading the external memcmp logic term without a region. These are retained diagnostics, not accepted alternate proofs. No resource limits were increased.

The final caller closes **6/8 supplemental goals**, with 169 Valid, three Unknown and two Partially proven selected properties. Its two failed self-comparison assertions need stronger functional postconditions or a supported actual-body caller proof. Fourteen of sixteen assertions pass in Eva alone. The caller retains unwritten zero/oversized payloads, a one-bit prefix with unwritten suffix, arbitrary bytes/words, self aliases and the full invalid-family domain. An initial expanded caller timed out at 120 seconds; the final modular replay completes.

Two of three ordinary From clauses validate. The mixed-length IPv6 clause remains Unknown. A separate caller splits all 129 valid lengths into constant call sites and retains the full oversized size_t interval: the same IPv6 clause validates there. Merely using a switch left the default interval imprecise; an explicit oversized guard resolved that dependency check. Eight of nine assertions in this control pass in Eva; the merged zero-result assertion remains Unknown. This targeted dependency evidence does not close the independent or caller proof gaps.

ASan/UBSan pass **853348 dispatcher calls plus two direct NULL-helper controls**. Tests use an independent numeric bit oracle, all 256 byte patterns, both families, three storage positions, four differences, every length0..129 plus UINT32_MAX/SIZE_MAX boundaries, self aliases, every individual differing bit, eight family tags, complete input frames and minimally initialized inputs. This is finite runtime evidence.

Input freezes, exact schedules, native token/preprocessing equality, strict caller compilation, 31 policy tests and fourteen feature tests pass. No proof is registered. The initial preparation script stopped on a missing header contract before launching analyses; the header contract was then inserted explicitly. Subsequent dependency-label corrections and caller partitions are retained with the earlier artifacts.

Replay from CycloneTCP into fresh directories (unproved exits expected):

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/ip-prefix-dispatch-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_ip_prefix_dispatch_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_ip_prefix_dispatch_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_ip_prefix_dispatch_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_ip_prefix_dispatch_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_ip_prefix_dispatch_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
python3 proof/frama-c/codebase/verify_ip_prefix_dispatch_length_controls.py --run FRESH --out FRESH_LENGTH_CONTROLS
python3 proof/frama-c/codebase/verify_ip_prefix_dispatch_body.py --run FRESH --out FRESH_BODY
~~~
