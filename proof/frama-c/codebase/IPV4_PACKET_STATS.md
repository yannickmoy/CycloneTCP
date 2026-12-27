# IPv4 packet statistics

`ipv4UpdateInStats` and `ipv4UpdateOutStats` pass **41/41 and 107/107 independent goals**, including 27 and 81 runtime checks, under their existing contracts. Production source and headers are unchanged. Two concrete callers are registered to replace the baseline's dead caller paths; the final main replay validates 36/56 target properties and all 45 call preconditions for each function.

The existing contracts require writable, separate interface/context objects, initialized statistics blocks and initialized address-list fields. They bound writes to the two statistics blocks and establish termination. This checkpoint does not add universal exact-counter postconditions or precise target dependency clauses.

With the actual broadcast-classifier body inlined, the independent proofs pass **71/71 and 93/93**, including 53/71 runtime checks. Full callers pass **16/16 and 20/20** and validate all 60 genuine assertions. A separate modular input proof and fresh 41/41 helper proof also pass.

The callers cover global broadcast, directed broadcast with a noncontiguous mask, an unnamed non-invalid state, multicast, unicast and /32 exclusion. Counter wraparound and maximum size_t lengths are checked. The enabled-statistics profile has one address slot; other capacities and disabled-statistics configurations are outside this checkpoint.

**6,291,456 actual counter calls and 3,145,728 classifier calls pass ASan/UBSan**, using an independent per-bit classification oracle and complete interface/context byte frames. Tests include three mask partitions, four states, four address constructions and full-width counter/length samples. Objects remain separate as required by the existing contract.

Seven strict callers, two false-postcondition and two negative-variant controls, source/body audits and 31 policy plus 15 feature tests complete the evidence. No executable code, source annotation or library model changed.

[Evidence](ipv4-packet-stats-results.json), [caller registration patch](ipv4-packet-stats-contexts.patch).

~~~sh
python3 proof/frama-c/codebase/verify_ipv4_packet_stats.py --run proof/frama-c/codebase/out-ipv4-packet-stats-baseline --side in --out FRESH_IN
python3 proof/frama-c/codebase/verify_ipv4_packet_stats.py --run proof/frama-c/codebase/out-ipv4-packet-stats-baseline --side out --out FRESH_OUT
python3 proof/frama-c/codebase/verify_ipv4_packet_stats_native.py --run proof/frama-c/codebase/out-ipv4-packet-stats-baseline --out FRESH_NATIVE
~~~
