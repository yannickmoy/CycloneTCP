# DHCP configuration reset

[Evidence](dhcp-reset-results.json), [annotation patch](dhcp-reset-annotations.patch), [caller replay](verify_dhcp_reset_context.py), [capacity replay](verify_dhcp_reset_three_addresses.py), [native checks](verify_dhcp_reset_native.py).

**dhcpClientResetConfig passes 77/77 independent WP goals** and is registered for the recorded profile (one address slot and two DNS slots). A separate three-address/two-DNS profile also passes **77/77**. These are two configurations of one function, not two production successes. All fourteen From locations validate in the final default caller. The function has no callees.

The contract requires a readable client context, initialized interface/index/manual-DNS metadata, a writable interface and an in-range address index. It does not require old address or DNS contents to be initialized, or add a separation requirement. It specifies invalidation and initialization of the address, state, subnet mask and gateway selected on entry. Automatic DNS clears and initializes the DNS list. A nonzero manual flag preserves DNS contents and their initialization state; its behavior frame excludes DNS writes. Other address entries and the selected entry's conflict field are outside the write frame. Termination is proved with the bounded DNS loop.

**The complete modular caller remains unresolved.** In the default profile, 21/23 supplemental goals pass; 112 selected properties are Valid, five Partially proven and two Unknown. The unresolved goals are `typed_proofEvaGeneratedEntry_assert_manual_dns_first` and `typed_proofEvaGeneratedEntry_assert_manual_dns_second`. All eighteen call preconditions are Valid and there are no Dead selected properties. The three-address caller additionally leaves `typed_proofEvaGeneratedEntry_assert_other_addresses_unwritten` open. These caller limitations do not remove the independently proved function postconditions, but are not reported as full caller acceptance.

Callers exercise automatic DNS with unwritten old fields, all configured address indices, arbitrary uint32 DNS values and sentinels, the full signed-int nonzero manual-flag domain, and manual DNS with unwritten slots. The native matrix separately passes **4,224 actual calls under ASan/UBSan** across address capacities 1/3/7 and DNS capacities 1/2/4, eight manual flags including signed extremes, sixteen byte patterns and every address slot. Every native call checks the complete interface envelope and client-context frame. This finite matrix does not certify every configuration or input object.

The first contract used post-state address-index expressions and passed 72/75 independent goals. Capturing the interface and index from entry corrected that specification. A manual initialization-preservation clause also exposed a label issue: a no-write control fails to prove the wrapped `\old(\initialized(p))` form but proves explicit `\initialized{Pre}(\at(p,Pre))`. A second call control proves the explicit Pre-label version; the explicit Old-label caller remains open. The final contract uses the successful explicit Pre form. These are isolated tool-encoding controls, not additional production proofs. A conservative self-dependency for DNS contents closes From's remaining overapproximation without requiring initialized old DNS data.

Moving the same manual preservation promises into conditional default postconditions did not close the modular caller. A no-pruning retry likewise left the two assertions open. An actual-body inlining diagnostic, with the selected callee's annotations removed and native preprocessing checked, passed only 6/10 supplemental goals; it also had six expected dead guards in the fixed manual-DNS call's automatic branch, a missing loop frame and an unsupported alignment predicate. It is not accepted as a caller proof. The original modular and all diagnostic results remain available. No executable C, library model or input-domain restriction was used to force success.

The primary definition contract and matching header copy contain six requirements, twelve postconditions, four From statements over fourteen locations, two complete/disjoint behaviors, one termination and one no-exit clause. The DNS loop has three invariants, one frame and one variant; no body assertion or assumed helper effect was added. Native preprocessing equivalence, strict caller type checks, stable input hashes, 30 policy tests and nine feature tests pass. Accepted independent logs contain no incompatible-cast, union or implicit-separation warning. Earlier checkpoints for other functions remain historical and source-bound.

Replay from the CycloneTCP root into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/dhcp-reset-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_dhcp_reset_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_dhcp_reset_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_dhcp_reset_three_addresses.py --run FRESH --out FRESH_THREE_ADDRESSES
python3 proof/frama-c/codebase/verify_dhcp_reset_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXT
python3 proof/frama-c/codebase/verify_dhcp_reset_native.py --run FRESH --out FRESH_NATIVE
~~~
