# DHCPv6 server identifier comparison

`dhcpv6ClientCheckServerId` remains unproved in general. Its original-contract baseline passes **6/15 goals**. A field-specific, guarded contract reaches **17/22**, including all nine direct RTE checks. Four `memcmp` preconditions and the exact equality postcondition remain open; the direct RTE count therefore does not establish complete safety. Production C/H files and installed models are unchanged.

The contract reads only the two initialized length fields on a mismatch. Matching lengths require the two readable initialized byte prefixes; zero length explicitly retains the object-pointer requirement for the array address passed to the existing libc model. It does not impose an unconditional 130-byte length bound, writable inputs, or separation. `SIZE_MAX` mismatches, read-only storage and identifier overlap remain admitted. The actual `swapInt16` body passes **2/2** goals. DHCPv6 client and IPv6 are enabled; native preprocessing is identical to the annotation-only views.

The Typed model loses the unsigned-byte-to-char relationship used by the local `memcmp` contract. Restricting the theorem to unequal lengths or zero length gives **20/22**, with zero-length char-view validity still open. Explicit char-view preconditions and equality do not improve either count; this diagnostic is not adopted as a model repair. A narrower, explicitly length-mismatching theorem passes **22/22**. Its `memcmp` branch is unreachable under that scope, so its dead properties are not evidence for the matching-length case.

General Eva reports **78 Valid, five Unknown, and one deliberately false Invalid/unreachable assertion**. Three genuine caller assertions and50 caller preconditions pass; equality/difference assertions and the target dependency clause remain open. Mismatch Eva reports **28 Valid, eight Dead, one Unknown and one false assertion**: both genuine assertions,12 caller preconditions and both target/helper From clauses pass. The remaining swap postcondition is independently proved. Combined WP consistently aborts with `Undefined array-size (uint8[])`, including stack-only mismatch callers and simplified contracts. No combined success is claimed.

**397,957 ASan/UBSan calls** pass using the original comparator, actual swap helper and libc: every raw16-bit length with a `SIZE_MAX` mismatch and exact header-only allocations; lengths0..130 with256 byte patterns, equal/different buffers and packed offsets0/1/3; read-only zero/three-byte inputs;131 allocated exact identifier aliases; and unchanged whole-input frames. The read-only three-byte fixture uses GCC's static flexible-array initializer. These finite checks do not close the model gap.

Six caller files pass strict native type checks. A false result postcondition is rejected,0/1. All31 policy and15 feature tests pass. [Evidence](dhcpv6-server-id-results.json) preserves input hashes, commands, failed parses, model errors and controls; [patch](dhcpv6-server-id-proof.patch) contains the maintained replay drivers.

Replay from `CycloneTCP`, using fresh output directories:

~~~sh
python3 proof/frama-c/codebase/verify_dhcpv6_server_id.py --run proof/frama-c/codebase/out-net-mac-third --baseline --out FRESH_BASELINE
python3 proof/frama-c/codebase/verify_dhcpv6_server_id.py --run proof/frama-c/codebase/out-net-mac-third --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_dhcpv6_server_id.py --run proof/frama-c/codebase/out-net-mac-third --mismatch-only --out FRESH_MISMATCH
python3 proof/frama-c/codebase/verify_dhcpv6_server_id_native.py --run proof/frama-c/codebase/out-net-mac-third --proof-run FRESH_GENERAL --out FRESH_NATIVE
~~~
