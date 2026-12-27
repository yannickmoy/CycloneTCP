# Ethernet destination filtering

`ethCheckDestAddr` remains unreviewed at **77/101 independent goals**, including27/34runtime checks. Production files are unchanged. VLAN traversal remains enabled; IGMP router support is disabled in the existing profile. The automatic baseline timed out.

The general candidate follows the actual bounded logical-interface walk, including cyclic parent graphs. Its preconditions cover MAC bytes through the final returned node and parent fields actually eligible for traversal. Nonbroadcast multicast inputs conservatively require all filter counts and the addresses of active entries. General pointer, comparison and initialization obligations remain open, and no precise general dependency contract is claimed.

An explicit **zero traversal bound** scope still executes the complete destination filter. It passes81/97; exact acceptance values give81/98. A checked loop frame prevents forgetting the unchanged interface pointer in the non-executing parent loop. The remaining goals include twelve memcmp prerequisites, two pointer checks and filter-count validity/initialization. This scope is not a general helper proof.

Expanding the fixed12filter entries preserves this profile's requirements and makes all310callerpreconditions and the dependency clause validate. Its independent result remains81/97. A fully initialized caller passes11/11target goals, but its full proof passes13/18: five expected-result assertions remain open. Logs report unsupported `memcmp` logic and structure-to-byte conversions. Target-only results do not certify the full caller.

**757,768 actual calls pass ASan/UBSan** against an independent bytewise traversal/filter oracle. Tests cover all64three-nodeparent graphs, bounded cycles, zero/nonzero address masks, sparse filters, first/last matches, readonly objects, aliasing queries and partially initialized inputs. One early-match fixture leaves later filter counts uninitialized and lies outside the conservative formal preconditions.

Nine strict callers, four false-postcondition controls, rejected removed-bound/negative-variant controls, source/body audits and31policy/15feature tests complete the evidence. Initial header-order and output-directory failures are preserved. No libc model, executable code or production annotation was changed.

[Evidence](ethernet-destination-results.json); full candidate views: [general](ethernet-destination-general-proof.patch), [zero bound](ethernet-destination-zero-bound-proof.patch), [exact local acceptance](ethernet-destination-zero-bound-values-proof.patch), [expanded entries](ethernet-destination-zero-bound-expanded-proof.patch).

~~~sh
python3 proof/frama-c/codebase/verify_ethernet_destination.py --run proof/frama-c/codebase/out-ethernet-destination-baseline --mode general --out FRESH_GENERAL
python3 proof/frama-c/codebase/verify_ethernet_destination.py --run proof/frama-c/codebase/out-ethernet-destination-baseline --mode zero-bound-expanded --out FRESH_EXPANDED
python3 proof/frama-c/codebase/verify_ethernet_destination_native.py --run proof/frama-c/codebase/out-ethernet-destination-baseline --out FRESH_NATIVE
~~~
