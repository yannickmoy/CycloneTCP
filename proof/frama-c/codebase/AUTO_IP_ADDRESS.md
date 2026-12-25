# Auto-IP address generation

[Evidence](auto-ip-address-results.json), [annotation patch](auto-ip-address-annotations.patch).

**autoIpGenerateAddr remains unproved: 47/48 independent goals pass.** All18 generated runtime/initialization checks pass. The open goal is the inclusive network-order address range, `typed_autoIpGenerateAddr_ensures_3`. Actual helper bodies close151 goals: bit generator118, word generator31 and swapInt32 two. All seven target/helper From clauses validate in the stated caller.

The contract requires only a valid AutoIpContext, its initialized valid netContext pointer, the36 initialized state bytes and initialized entropy. The old output address and unused fields need not be initialized. There is no separation requirement. The output must lie from169.254.1.0 through169.254.254.255 inclusive, with initialized output and original generator state. Only those regions may change. The state postcondition retains the entry netContext pointer to accommodate overlap.

The disjoint-object caller closes11/12 supplemental goals and91/92 selected properties. All ten caller assertions validate after WP. Its one Unknown property is the same address-range postcondition; no combined proof is claimed. Native alias controls do not establish formal coverage of arbitrary Typed union views.

Two isolated candidates add an address-round-trip assertion. Each closes48/49 goals, moving the open obligation to that assertion. The second matches the equality with the built-in33-bit decomposition tactic, but the decomposition remains incomplete. Neither candidate is adopted. A negative control changes the host-order upper bound from inclusive to strict: the previously valid host-bound assertion fails, while46/48 goals still pass. The original host bound remains unchanged.

ASan/UBSan pass72,704 actual calls:4,608 ordinary cases,3,072 native overlap cases, and all65,024 interval values including both endpoints. Controls cover all256 state-byte patterns, six entropy partitions and three context slots. The oracle uses the actual word generator on a clone plus independently written numeric modulo and byte serialization. Overlap views include generator state over the context-pointer field; the overwritten pointer is not dereferenced afterward.

WP skips generated statement specifications for the inlined generator and byte-swap blocks. Their actual bodies, loop invariants and callee preconditions remain checked, with separate helper closure. Those skipped specifications are not counted as proved. Ignored function-pointer calls are in unrelated parsed functions. Generic alignment/function-pointer limitations remain visible. The selected profile is little-endian; no installed model was changed.

Strict native caller builds, production-token/preprocessing equality, stable input hashes,31 policy tests and14 feature tests pass. No executable statement changed. The target stays reviewed=false.

Replay from CycloneTCP into a fresh output directory:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/auto-ip-address-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
~~~

Companion drivers: verify_auto_ip_address_{context,dependencies,helpers,native,native_contexts}.py, with --run FRESH --out FRESH_MODE. Exact diagnostic commands and candidate sources are retained under out-auto-ip-address-next.
