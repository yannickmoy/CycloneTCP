# DHCPv6 relay default settings

[Evidence](dhcpv6-relay-defaults-results.json), [annotation patch](dhcpv6-relay-defaults-annotations.patch).

**dhcpv6RelayGetDefaultSettings remains unresolved: 40/41 independent goals.** The whole IPv6-address initialization postcondition remains Unknown, and Typed reports union-model soundness warnings on the copy, constants and postconditions. Region aborts in existing signed-byte string logic without a region. The caller closes 10/10 supplemental goals, with 59 Valid properties and one Unknown From clause; its green output checks do not remove the union warning. The registry remains unreviewed.

The contract requires writable settings and a client-interface capacity representable by uint_t; the recorded active relay profile has eight slots. No old settings value needs initialization, and there is no separation requirement. It specifies the service stack size and priority, NULL server/client interfaces, zero client count, an exact copy of DHCPV6_ALL_SERVERS_ADDR, output initialization, unconditional termination and field-level effects. Three checked loop invariants retain bounds, the NULL prefix and initialized prefix. The contract is scoped to the no-RTOS task-parameter layout; other RTOS layouts are not certified.

The actual Common/os_port_none.c task-default object and dhcpv6_common.c multicast constant are supplied as source units. The address initializer is ff05::1:3. No synthetic constant definition or assumed helper contract is used. The selected initializer makes no calls. An incompatible task-callback conversion warning belongs to unselected dhcpv6RelayStart; that function is not verified here. Identical duplicate no-RTOS units in the caller command are coalesced by Frama-C, with their warnings retained.

The ordinary caller validates four of five From locations. Array-loop state merging leaves a SELF dependency on clientInterfaces, although the loop assigns every slot. A separate replay of the same caller with all eight iterations unrolled (ulevel 9) validates all five From locations without changing the domain or contract. Eva proves fifteen of seventeen caller assertions; WP closes the remaining two. Controls cover initially unwritten settings, arbitrary neighboring markers, exact defaults, repeated resets after live/one-past interface pointers and full-width scalars, and an unwritten interface pointee.

ASan/UBSan tests pass **157977 calls**: all 3^9 NULL/live/one-past interface-pointer combinations, four scalar boundary patterns and two consecutive resets, plus 256 object-byte patterns and initially unwritten settings. The native oracle uses explicit network-order bytes for ff05::1:3, compares every default field and checks every byte outside permitted writes, including the interface pointee and surrounding markers. Padding within assigned aggregates is permitted by the frame and is not constrained by the value oracle.

Two initial profile attempts failed before proof because a tightly written 0..MACRO range prevented preprocessing expansion inside initialization predicates. Separating range tokens corrected the annotations without changing their meaning or executable code. Four waiting companion launchers were stopped before analysis for each failure. A first unrolling diagnostic placed ulevel after the first -then and triggered a duplicate-strategy parse error; the corrected diagnostic sets it before project creation. All failed inputs and logs are retained separately.

One strict native caller check, token/preprocessing equality, stable hashes, 31 policy tests and twelve feature tests pass. No installed model or production executable changed.

Replay from CycloneTCP into fresh directories:

~~~sh
python3 proof/frama-c/codebase/verify_codebase.py --all-codebase --individual --selection-file proof/frama-c/codebase/dhcpv6-relay-defaults-selection.json --out FRESH --jobs 1 --prover-jobs 2 --timeout 3 --wall-timeout 120 --eva-timeout 90 --context-wp-timeout 100 --contract-interfaces --context-after-proved --continue-on-model-warnings --string-model local-no-non-escaping --eva-before-wp
python3 proof/frama-c/codebase/verify_dhcpv6_relay_defaults_context.py --run FRESH --out FRESH_CONTEXT
python3 proof/frama-c/codebase/verify_dhcpv6_relay_defaults_dependencies.py --run FRESH --out FRESH_DEPENDENCIES
python3 proof/frama-c/codebase/verify_dhcpv6_relay_defaults_native.py --run FRESH --out FRESH_NATIVE
python3 proof/frama-c/codebase/verify_dhcpv6_relay_defaults_native_contexts.py --run FRESH --out FRESH_NATIVE_CONTEXTS
~~~
