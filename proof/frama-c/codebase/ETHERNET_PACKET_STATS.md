# Ethernet packet statistics

Both functions remain **unreviewed**. With statistics enabled, the broad independent candidates pass **35/39 input** and **42/46 output** goals. All17/20direct runtime checks pass, but four `memcmp` preconditions remain open for packed-MAC byte validity and initialization. This is not complete call safety.

Exact classification candidates pass35/43 and42/50; all four classification postconditions remain open as well. The output candidate explicitly separates the destination address from `outOctets`: that counter is written before the address is compared. The broad candidate permits overlap and specifies bounded counter changes instead. Both require all selected direction's counter fields to be valid and initialized; this is stronger than branch-minimal initialization.

All nine dependency clauses validate after including the broadcast constant as an indirect dependency. General combined callers remain4/11each, with seven unknown classification assertions. Classified combined callers remain4/5each, with the broadcast postcondition unknown. Their caller assertions rely on the candidate postconditions and do not close the independent proof. All caller preconditions validate. Existing Typed/Hoare union warnings and the opaque library comparison remain visible.

**524,294 native calls** pass ASan/UBSan:262144ordinary calls,262144overlap diagnostics and six partially initialized cases. The actual functions, original broadcast constant and host libc comparison are used. An independent ordered oracle checks whole-object frames and wraparound. In26214overlap fixtures, the octet write changes classification. These are configured GCC object-representation diagnostics, not a portable aliasing or production-defect claim. The partial cases are outside the all-counter initialization contract.

Six strict callers, four rejected false postconditions, preprocessing/body audits and31policy/15feature tests pass. Initial project-reset and conflicting-declaration failures are retained; final runs consistently use the candidate header in both translation units. Production code and installed models are unchanged.

[Evidence](ethernet-packet-stats-results.json); [broad candidate](ethernet-packet-stats-general-proof.patch); [classification candidate](ethernet-packet-stats-classified-proof.patch).

Replay from CycloneTCP using fresh directories (choose in/out and general/classified):

~~~sh
python3 proof/frama-c/codebase/verify_ethernet_packet_stats.py --run proof/frama-c/codebase/out-ethernet-packet-stats-baseline --side in --mode general --out FRESH_IN
python3 proof/frama-c/codebase/verify_ethernet_packet_stats.py --run proof/frama-c/codebase/out-ethernet-packet-stats-baseline --side out --mode classified --out FRESH_OUT
python3 proof/frama-c/codebase/verify_ethernet_packet_stats_native.py --run proof/frama-c/codebase/out-ethernet-packet-stats-baseline --out FRESH_NATIVE
~~~
