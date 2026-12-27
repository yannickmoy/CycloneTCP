# Ethernet and IPv4 IGMP recognition

The **IPv4 helper is reviewed**:23/23 independent actual-body goals, including8runtime checks. Its integrated annotations pass56/56 standard goals and11runtime checks. The canonical caller validates all30call preconditions. The contract now follows conditional field reads and states the exact recognition result; it also includes the protocol's indirect dependency. Executable C is unchanged.

The **Ethernet wrapper remains unreviewed at31/37**, including12/17runtime checks. Packed payload reads and the exact result remain open. The **guarded scope passes29/29**: unicast Ethernet, another EtherType, or a payload shorter than20bytes returnsFALSE without reading the payload. This permits aNULL payload while requiring the Ethernet fields actually inspected. IPv4 remains enabled and both real helpers are inlined.

Concrete target-only combined replays pass2/2 each. Ethernet general/guarded callers validate60/15preconditions and2/1dependencies; the IPv4 caller validates30preconditions and all3dependencies. Their8/4/6genuine assertions pass. Full concrete caller WP aborts on flexible arrays. A symbolic contract-copy helper replay passes8/8 but retains an unknown entry-validity property and four dependency properties across caller/target; those are not counted as complete.

**720,900 actual Ethernet calls** and **393,220 standalone IPv4 calls** pass ASan/UBSan against an independent integer oracle. Tests include all16-bit fragment fields, protocol/address samples, non-IPv4 types, NULL-payload guards, partial and read-only objects, overlaps and complete initialized-object frames. DF and the reserved flag do not prevent recognition: the function checks only fragmentation bits, multicast destination and protocol, not overall packet validity.

Ten strict callers, four rejected false postconditions, source/helper audits and31policy/15feature tests complete the controls. The Ethernet source is unchanged. The IPv4 helper's annotations and canonical caller are integrated; other configurations and earlier proof checkpoints are not recertified.

[Evidence](ethernet-igmp-trap-results.json); [adopted IPv4 annotations](ipv4-igmp-trap-proof.patch); Ethernet candidate view patches: [general](ethernet-igmp-trap-general-proof.patch), [guarded](ethernet-igmp-trap-guarded-proof.patch).

~~~sh
python3 proof/frama-c/codebase/verify_ethernet_igmp_trap.py --run proof/frama-c/codebase/out-ethernet-igmp-trap-baseline --target ipv4 --context target --out FRESH_IPV4
python3 proof/frama-c/codebase/verify_ethernet_igmp_trap.py --run proof/frama-c/codebase/out-ethernet-igmp-trap-baseline --mode guarded --context target --out FRESH_GUARDED
python3 proof/frama-c/codebase/verify_ethernet_igmp_trap_native.py --run proof/frama-c/codebase/out-ethernet-igmp-trap-baseline --out FRESH_NATIVE
~~~
