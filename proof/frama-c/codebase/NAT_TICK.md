# NAT session expiry

[Evidence](nat-tick-results.json), [annotation patch](nat-tick-annotations.patch).

**natTick passes 72/72 actual-body goals**, after removing only the clock declaration contract and inlining the pinned implementation. The actual clock separately passes **2/2** goals. Ordinary modular verification remains **73/76**, with `typed_natTick_assert_rte_initialization_9`, `_15`, and `_19` unresolved at uses of the clock result. The ordinary registry entry remains unreviewed.

The caller passes **31/31** supplemental goals and **130/130** selected properties, with no selected Dead properties. The target's From location and the clock's From location validate. Eva proves ten of fourteen caller assertions; WP closes four.

The contract establishes termination, memory safety, protocol-only writes, initialized output protocols, and for each session a protocol equal to its input value or NONE. NULL returns without accesses. A non-NULL context requires a readable context, initialized count and clock; positive counts require an initialized table pointer and readable session array with initialized protocols. Only nonzero protocols require initialized timestamps and writable protocol fields. Protocol fields must be separated from reread count/pointer metadata. Counts retain the full uint32 range conditional on storage; no net-context/running-state or unrelated-field requirements are added. Zero-protocol tables may be read-only and have unwritten timestamps; empty contexts may have an unwritten session pointer. The proof does not establish an exact volatile-clock expiry predicate.

The caller covers NULL, empty, zero protocols with timestamps unwritten, counts 0..4, TCP/UDP/ICMP and full uint32 opaque protocols/timestamps/ticks, frames and repeated calls. These finite heaps do not replace the independent actual-body proof. The code applies the ICMP timeout to every nonzero protocol other than TCP/UDP; no protocol-enum restriction is introduced.

An initial generic parse failed because the contract guard depended on a per-target model header absent from that parse. Switching to the existing no-RTOS backend guard repaired preprocessing without changing the target theorem. The second actual-body attempt passed 71/72, and the caller 30/31, with a loop-footprint inclusion goal lacking the index bound. The final loop footprint explicitly clamps the prefix by the entry count; it denotes the same prefix under the proved invariant. Contracts and input domain remain unchanged. The final run passes all actual-body and caller obligations. Failed attempts, the printed frame diagnostic and source snapshots are retained.

The proof uses the actual default no-RTOS clock, host clock branches disabled, identity tick conversion and the established per-target addressable systemTicks setting. No new clock axiom or separation hypothesis is added. The body replay verifies token equality, absence of the inlined callee contract/call, retention of loop annotations, and native preprocessing equality. Generated configuration/interfaces/commands are explicitly included in before/after hashes.

Native ASan/UBSan checks execute **786437 actual calls**, using a uint64 modulo oracle for uint32 elapsed time. Three full-width tick/opaque-protocol partitions, counts 0,1,2,4, timeout-1/timeout/timeout+1/UINT32_MAX ages, wraparound, 256 context/table patterns, and NULL/static-const/empty pointer cases pass. Exact expirations and complete context/session/clock frames are checked in single-threaded runs. One strict native caller check, token/preprocessing equality, stable hashes, 31 policy and twelve feature tests pass. No executable C or installed-model changes.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/nat-tick-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_nat_tick_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_nat_tick_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_nat_tick_body.py --run FRESH --out FRESH_BODY
python3 proof/frama-c/codebase/verify_nat_tick_helpers.py --run FRESH --out FRESH_HELPERS
python3 proof/frama-c/codebase/verify_nat_tick_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_nat_tick_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
