# IGMP and MLD delay bounds

[Evidence](multicast-random-delay-results.json), [annotation patch](multicast-random-delay-annotations.patch).

**igmpGetRandomDelay and mldGetRandomDelay each pass 108/108 independent goals**, including 34 runtime/initialization checks. Both are registered. Actual generator bodies pass 220 goals in each enabled profile: bit helper 118, word helper 31 and range helper 71. Each caller closes 16 supplemental goals and all 103 reachable selected properties. All 24 caller assertions validate after WP; 18 pass directly in Eva.

The contracts retain the full uint32 maximum. At or below the 200-unit tick threshold, the result is zero and there are no context reads or writes: NULL, one-past and entirely unwritten contexts remain allowed. Above the threshold, only context validity and initialized 36-byte state/entropy are required. The result is inclusively bounded by maxDelay-200; only state changes. Running, mutex, interface pointer and entropy are preserved. IGMP host/router/snooping and IPv4 are enabled; MLD node and IPv6 are enabled. These are safety, termination, initialization and range guarantees, with no delay-distribution or security-strength claim.

Each caller report also contains 27 Dead properties from expanded range-helper branches. A saved-Eva parsed-body audit locates them in the full-width special case and range fallback. The generated caller has min=0 and 1 <= max=maxDelay-200 <= UINT32_MAX-200, making both max==UINT32_MAX and max<=min impossible. All 27 are explicitly excluded, never counted as Valid. The ordinary generated path reaches the real word and bit helpers; their clauses validate. The generic context driver therefore still exits nonzero on Dead rows, despite the reviewed reachable-property result.

All three target From clauses and six generator From clauses validate in each caller. Initially the range helper's two clauses were Unknown because min/max were listed only as direct dependencies. Their actual branch-control uses are now also listed as indirect:min and indirect:max. An isolated correction validated both clauses before adoption, and the affected main/caller/helper/native checks were replayed. No precondition, functional postcondition or executable statement changed. The range helper's old standalone reviewed flag was cleared: this family validates its dependency clauses in the zero-based positive ranges these wrappers call, not every input pair admitted by the general helper.

The second bit-helper replays timed out without reports. Their earlier complete 118-goal proofs are reused only after a before/after Qed-print audit confirms that every generated obligation is identical. The audit normalizes only the copied source path and Qed elapsed times, retaining all formulas, hypotheses, headers, statuses and ordering. The sole changed C/header file differs only in the unrelated range-helper dependency clause; the bit helper calls no other function. The word and range helpers were reproved after the change.

The bit helper uses SMT followed by a checked split of its separately proved zero-or-one assertion. The signed-shift split has two Qed-valid children; no new axiom or installed model change is introduced. A negative control changes the generated delay bound from inclusive to strict: that false postcondition is rejected, with three of four selected postconditions still passing.

ASan/UBSan pass 53,082 actual wrapper calls, 26,541 per function. Controls cover all 256 state-byte patterns, twelve maximum partitions including full uint32 extremes, every maximum from 0 through 512 on four seeds, three context slots, NULL/one-past fallback calls and all 201 fallback maxima on an unwritten context. Results and whole-context frames are compared with the actual range helper on a cloned context, with independent bound checks. These are finite delegation/frame controls, not an independent generator implementation.

Strict native caller builds, production-token and preprocessing equality, stable hashes, 31 policy tests and fourteen feature tests pass. No feature selector or installed model changed. Registration changes only these two reviewed flags; the helper's broader review remains open. Historical raw unreviewed_target statuses and the initial Unknown dependency clauses remain intact.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/multicast-random-delay-selection.json --out FRESH --jobs 2 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
~~~

Companion drivers are verify_multicast_random_delay_{context,dependencies,helpers,native,native_contexts}.py with --run FRESH --out FRESH_MODE. The saved-Eva audits and exact excluded rows are under out-multicast-random-delay-next/dead-branch-audit-second and the evidence JSON.
