# LLDP port-address generation

[Evidence](lldp-port-address-results.json), [annotation patch](lldp-port-address-annotations.patch).

**lldpGeneratePortAddr remains open at 78/79 independent goals**, including 46 scheduled runtime/initialization checks. The outstanding goal is output-byte initialization. Typed explicitly warns that union-field access might be unsound. Region aborts in the string axiomatic model without a report. The target remains unreviewed.

The contract retains the full uint8 port index and uint32 port count. It requires only the pointers, count and source MAC bytes read by the body, plus the index when the count exceeds one. Old output and unrelated fields can be unwritten. It specifies output initialization, exact single-port copy bytes, the multiple-port least-significant-byte result and the MAC-only write frame. Six loop invariants and a bounded decreasing variant cover the carry loop. Relating the first carry/source byte to their entry values closes the initial failed invariant-preservation obligation.

The initial contract missed a C requirement on the whole-structure copy: overlapping source and destination must be exactly identical, otherwise they must be disjoint. The corrected requirement is guarded by numPorts<=1. It does not restrict partial overlaps in the byte-loop branch. The first native overlap test failed at seed0/index0/upper-overlap/copy; that case is outside the corrected contract and is retained only as a diagnostic. No production code was changed.

The caller closes all 18 supplemental WP goals and 117 selected properties, including eleven assertions; one multiple-port From clause remains Unknown. The single-port From clause validates. From reports output self-dependence in the carry loop. Six-iteration unrolling, path partitioning sufficient for its carry branches, and an isolated byte-range frame candidate all leave that clause Unknown. None is adopted, and no unsupported old-output dependency or initialized-old-output requirement is added.

ASan/UBSan pass 393,219 calls: 262,144 disjoint cases, 131,072 valid byte-loop overlap cases and three minimally initialized controls. The disjoint matrix covers all 256 source-pattern seeds and indices and port counts0,1,2,UINT_MAX, checking a uint64 big-endian addition oracle and complete port/context/interface frames. Two aligned union layouts shift the source and destination by four bytes; their reference follows each current source-byte read with unsigned sum/division carry arithmetic. Full48-bit addition is tested, not formally specified or proved. Native union controls do not establish formal union-model correctness.

A negative caller falsely claims an untouched field becomes initialized. The assertion is Invalid or unreachable while all eleven genuine assertions remain Valid. Supplemental WP still reports18/18, demonstrating why the full property report must be checked. An earlier placement caused two subsequent assertions to become Dead; that diagnostic is retained and the final control places the false assertion last.

Strict native caller builds, token/preprocessing equality, stable hashes,31 policy tests and14 feature tests pass. No installed model, feature selector or executable statement changed. Caller successes remain qualified by the independent union-model gap and unresolved From clause.

Replay from CycloneTCP into a fresh output directory:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/lldp-port-address-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
~~~

Companion drivers: verify_lldp_port_address_{context,dependencies,native,native_contexts}.py with --run FRESH --out FRESH_MODE. Candidate, Region and negative-control commands remain under out-lldp-port-address-next; historical results retain their source/profile hashes.
