# Unresolved IPv4/IPv6 functions and Frama-C GUI commands

Combining the last complete [IP assessment](eva-local-results.json) with the
[new getter proofs](IPV6_GETTER_PRECONDITIONS.md), **201 of 282 IP functions**
still lack accepted full-contract proofs. **81 of 82 reviewed contract targets**
have recorded accepted proofs; only `ipv6SetPrefix` remains unresolved in that set.
The other 200 entries are outside the reviewed target set.

These are recorded outcomes, not a fresh 201-function rerun. GUI commands open the
current source using the saved independent-WP settings, not the restricted Eva
entry context or historical source files. Run them from the CycloneTCP root, one
GUI at a time. The launcher writes separate GUI outputs. Every command file in the
table was checked to exist locally; ignored outputs must be regenerated in an
independent checkout.

## Remaining reviewed target

The [latest combined Eva/WP run](IPV6_SET_PREFIX_CONTEXT.md) proves all 37 function
obligations in the generated entry context. The wrapper's unknown precondition is
reported separately. This index tracks independent full-contract proofs; see that
report for the combined-result GUI command.

`ipv6SetPrefix` exhausted the WP wall-clock budget. Earlier extended retries also
failed to produce a complete accepted certificate.

```sh
python3 proof/frama-c/gui.py \
  proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6SetPrefix/command.txt
```

To regenerate its command using a new output directory:

```sh
python3 proof/frama-c/codebase/verify_codebase.py --dirs ipv6 \
  --functions ipv6SetPrefix --individual \
  --string-model local-no-non-escaping --eva-before-wp \
  --jobs 1 --prover-jobs 1 --timeout 5 --wall-timeout 30 \
  --eva-timeout 5 --context-wp-timeout 8 \
  --out proof/frama-c/codebase/out-ip-prefix-gui-replay
```

Exit 1 is expected if it remains unresolved. Run the GUI separately, not after
`&&`, using the new directory's `ipv6__ipv6.c/ipv6SetPrefix/command.txt`.

`ipv6GetAnycastAddr` and `ipv6GetDnsServer` now prove all 20 obligations each
with explicit separation preconditions and aliased-memory modeling of the global
constant. Their [proof report](IPV6_GETTER_PRECONDITIONS.md) includes current GUI
commands. `ipv6CompPrefix`, `ipv6GetCommonPrefixLength`, `ipv6GenerateLinkLocalAddr`,
`ndpGetOption` and `ndpCheckOptions` also have recorded accepted proofs.

## Complete unresolved list

Statuses below are unsuccessful analysis outcomes, not confirmed runtime defects.
The table includes functions outside the reviewed contract set.

| Source | Function | Recorded status | Open in GUI |
| --- | --- | --- | --- |
| `ipv4/arp.c` | `arpAddStaticEntry` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__arp.c/arpAddStaticEntry/command.txt` |
| `ipv4/arp.c` | `arpEnable` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__arp.c/arpEnable/command.txt` |
| `ipv4/arp.c` | `arpEnqueuePacket` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__arp.c/arpEnqueuePacket/command.txt` |
| `ipv4/arp.c` | `arpProcessPacket` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__arp.c/arpProcessPacket/command.txt` |
| `ipv4/arp.c` | `arpProcessReply` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__arp.c/arpProcessReply/command.txt` |
| `ipv4/arp.c` | `arpProcessRequest` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__arp.c/arpProcessRequest/command.txt` |
| `ipv4/arp.c` | `arpRemoveStaticEntry` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__arp.c/arpRemoveStaticEntry/command.txt` |
| `ipv4/arp.c` | `arpResolve` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__arp.c/arpResolve/command.txt` |
| `ipv4/arp.c` | `arpSendProbe` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__arp.c/arpSendProbe/command.txt` |
| `ipv4/arp.c` | `arpSendReply` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__arp.c/arpSendReply/command.txt` |
| `ipv4/arp.c` | `arpSendRequest` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__arp.c/arpSendRequest/command.txt` |
| `ipv4/arp.c` | `arpTick` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__arp.c/arpTick/command.txt` |
| `ipv4/arp_cache.c` | `arpCreateEntry` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__arp_cache.c/arpCreateEntry/command.txt` |
| `ipv4/arp_cache.c` | `arpFlushCache` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__arp_cache.c/arpFlushCache/command.txt` |
| `ipv4/arp_cache.c` | `arpFlushQueuedPackets` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__arp_cache.c/arpFlushQueuedPackets/command.txt` |
| `ipv4/arp_cache.c` | `arpSendQueuedPackets` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__arp_cache.c/arpSendQueuedPackets/command.txt` |
| `ipv4/auto_ip.c` | `autoIpDeinit` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__auto_ip.c/autoIpDeinit/command.txt` |
| `ipv4/auto_ip.c` | `autoIpInit` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__auto_ip.c/autoIpInit/command.txt` |
| `ipv4/auto_ip.c` | `autoIpStart` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__auto_ip.c/autoIpStart/command.txt` |
| `ipv4/auto_ip.c` | `autoIpStop` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__auto_ip.c/autoIpStop/command.txt` |
| `ipv4/auto_ip_misc.c` | `autoIpChangeState` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__auto_ip_misc.c/autoIpChangeState/command.txt` |
| `ipv4/auto_ip_misc.c` | `autoIpGenerateAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__auto_ip_misc.c/autoIpGenerateAddr/command.txt` |
| `ipv4/auto_ip_misc.c` | `autoIpLinkChangeEvent` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__auto_ip_misc.c/autoIpLinkChangeEvent/command.txt` |
| `ipv4/auto_ip_misc.c` | `autoIpResetConfig` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__auto_ip_misc.c/autoIpResetConfig/command.txt` |
| `ipv4/auto_ip_misc.c` | `autoIpTick` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__auto_ip_misc.c/autoIpTick/command.txt` |
| `ipv4/icmp.c` | `icmpProcessEchoRequest` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__icmp.c/icmpProcessEchoRequest/command.txt` |
| `ipv4/icmp.c` | `icmpProcessMessage` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__icmp.c/icmpProcessMessage/command.txt` |
| `ipv4/icmp.c` | `icmpSendErrorMessage` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__icmp.c/icmpSendErrorMessage/command.txt` |
| `ipv4/ipv4.c` | `ipv4AddrToString` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4.c/ipv4AddrToString/command.txt` |
| `ipv4/ipv4.c` | `ipv4DispatchDatagram` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4.c/ipv4DispatchDatagram/command.txt` |
| `ipv4/ipv4.c` | `ipv4Init` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4.c/ipv4Init/command.txt` |
| `ipv4/ipv4.c` | `ipv4LinkChangeEvent` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4.c/ipv4LinkChangeEvent/command.txt` |
| `ipv4/ipv4.c` | `ipv4ProcessDatagram` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4.c/ipv4ProcessDatagram/command.txt` |
| `ipv4/ipv4.c` | `ipv4ProcessPacket` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4.c/ipv4ProcessPacket/command.txt` |
| `ipv4/ipv4.c` | `ipv4SendDatagram` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4.c/ipv4SendDatagram/command.txt` |
| `ipv4/ipv4.c` | `ipv4SendPacket` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4.c/ipv4SendPacket/command.txt` |
| `ipv4/ipv4.c` | `ipv4SetHostAddr` | `invalid_report` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4.c/ipv4SetHostAddr/command.txt` |
| `ipv4/ipv4.c` | `ipv4SetHostAddrEx` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4.c/ipv4SetHostAddrEx/command.txt` |
| `ipv4/ipv4.c` | `ipv4StringToAddr` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4.c/ipv4StringToAddr/command.txt` |
| `ipv4/ipv4_frag.c` | `ipv4CheckFragOverlap` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_frag.c/ipv4CheckFragOverlap/command.txt` |
| `ipv4/ipv4_frag.c` | `ipv4DropFragDatagram` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_frag.c/ipv4DropFragDatagram/command.txt` |
| `ipv4/ipv4_frag.c` | `ipv4FindHole` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_frag.c/ipv4FindHole/command.txt` |
| `ipv4/ipv4_frag.c` | `ipv4FlushFragQueue` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_frag.c/ipv4FlushFragQueue/command.txt` |
| `ipv4/ipv4_frag.c` | `ipv4FragTick` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_frag.c/ipv4FragTick/command.txt` |
| `ipv4/ipv4_frag.c` | `ipv4FragmentDatagram` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_frag.c/ipv4FragmentDatagram/command.txt` |
| `ipv4/ipv4_frag.c` | `ipv4InsertHole` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_frag.c/ipv4InsertHole/command.txt` |
| `ipv4/ipv4_frag.c` | `ipv4ReassembleDatagram` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_frag.c/ipv4ReassembleDatagram/command.txt` |
| `ipv4/ipv4_frag.c` | `ipv4SearchFragQueue` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_frag.c/ipv4SearchFragQueue/command.txt` |
| `ipv4/ipv4_misc.c` | `ipv4AddRouterAlertOption` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_misc.c/ipv4AddRouterAlertOption/command.txt` |
| `ipv4/ipv4_misc.c` | `ipv4CheckDestAddr` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_misc.c/ipv4CheckDestAddr/command.txt` |
| `ipv4/ipv4_misc.c` | `ipv4CheckSourceAddr` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_misc.c/ipv4CheckSourceAddr/command.txt` |
| `ipv4/ipv4_misc.c` | `ipv4GetBroadcastAddr` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_misc.c/ipv4GetBroadcastAddr/command.txt` |
| `ipv4/ipv4_misc.c` | `ipv4IsLocalHostAddr` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_misc.c/ipv4IsLocalHostAddr/command.txt` |
| `ipv4/ipv4_misc.c` | `ipv4SelectDefaultGateway` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_misc.c/ipv4SelectDefaultGateway/command.txt` |
| `ipv4/ipv4_misc.c` | `ipv4SelectSourceAddr` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_misc.c/ipv4SelectSourceAddr/command.txt` |
| `ipv4/ipv4_misc.c` | `ipv4TrapIgmpPacket` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_misc.c/ipv4TrapIgmpPacket/command.txt` |
| `ipv4/ipv4_misc.c` | `ipv4UpdateErrorStats` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv4__ipv4_misc.c/ipv4UpdateErrorStats/command.txt` |
| `ipv4/ipv4_misc.c` | `ipv4UpdateInStats` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_misc.c/ipv4UpdateInStats/command.txt` |
| `ipv4/ipv4_misc.c` | `ipv4UpdateOutStats` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-final/ip/ipv4__ipv4_misc.c/ipv4UpdateOutStats/command.txt` |
| `ipv4/ipv4_multicast.c` | `ipv4AcceptMulticastAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv4__ipv4_multicast.c/ipv4AcceptMulticastAddr/command.txt` |
| `ipv4/ipv4_multicast.c` | `ipv4CreateMulticastFilterEntry` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv4__ipv4_multicast.c/ipv4CreateMulticastFilterEntry/command.txt` |
| `ipv4/ipv4_multicast.c` | `ipv4DeriveInterfaceState` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv4__ipv4_multicast.c/ipv4DeriveInterfaceState/command.txt` |
| `ipv4/ipv4_multicast.c` | `ipv4DropMulticastAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv4__ipv4_multicast.c/ipv4DropMulticastAddr/command.txt` |
| `ipv4/ipv4_multicast.c` | `ipv4JoinMulticastGroup` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv4__ipv4_multicast.c/ipv4JoinMulticastGroup/command.txt` |
| `ipv4/ipv4_multicast.c` | `ipv4LeaveMulticastGroup` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv4__ipv4_multicast.c/ipv4LeaveMulticastGroup/command.txt` |
| `ipv4/ipv4_multicast.c` | `ipv4MulticastFilter` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv4__ipv4_multicast.c/ipv4MulticastFilter/command.txt` |
| `ipv4/ipv4_multicast.c` | `ipv4RemoveSrcAddr` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv4__ipv4_multicast.c/ipv4RemoveSrcAddr/command.txt` |
| `ipv4/ipv4_multicast.c` | `ipv4UpdateMulticastFilter` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv4__ipv4_multicast.c/ipv4UpdateMulticastFilter/command.txt` |
| `ipv6/icmpv6.c` | `icmpv6ProcessDestUnreachable` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__icmpv6.c/icmpv6ProcessDestUnreachable/command.txt` |
| `ipv6/icmpv6.c` | `icmpv6ProcessEchoRequest` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__icmpv6.c/icmpv6ProcessEchoRequest/command.txt` |
| `ipv6/icmpv6.c` | `icmpv6ProcessMessage` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__icmpv6.c/icmpv6ProcessMessage/command.txt` |
| `ipv6/icmpv6.c` | `icmpv6ProcessPacketTooBig` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__icmpv6.c/icmpv6ProcessPacketTooBig/command.txt` |
| `ipv6/icmpv6.c` | `icmpv6SendErrorMessage` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__icmpv6.c/icmpv6SendErrorMessage/command.txt` |
| `ipv6/ipv6.c` | `ipv6AddrToString` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6AddrToString/command.txt` |
| `ipv6/ipv6.c` | `ipv6FormatFragmentHeader` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6FormatFragmentHeader/command.txt` |
| `ipv6/ipv6.c` | `ipv6FormatHopByHopOptHeader` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6FormatHopByHopOptHeader/command.txt` |
| `ipv6/ipv6.c` | `ipv6GetDefaultRouter` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6GetDefaultRouter/command.txt` |
| `ipv6/ipv6.c` | `ipv6GetGlobalAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6GetGlobalAddr/command.txt` |
| `ipv6/ipv6.c` | `ipv6GetLinkLocalAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6GetLinkLocalAddr/command.txt` |
| `ipv6/ipv6.c` | `ipv6GetPrefix` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6GetPrefix/command.txt` |
| `ipv6/ipv6.c` | `ipv6Init` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6Init/command.txt` |
| `ipv6/ipv6.c` | `ipv6LinkChangeEvent` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6LinkChangeEvent/command.txt` |
| `ipv6/ipv6.c` | `ipv6ParseAhHeader` | `invalid_report` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6ParseAhHeader/command.txt` |
| `ipv6/ipv6.c` | `ipv6ParseDestOptHeader` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6ParseDestOptHeader/command.txt` |
| `ipv6/ipv6.c` | `ipv6ParseEspHeader` | `invalid_report` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6ParseEspHeader/command.txt` |
| `ipv6/ipv6.c` | `ipv6ParseHopByHopOptHeader` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6ParseHopByHopOptHeader/command.txt` |
| `ipv6/ipv6.c` | `ipv6ParseOptions` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6ParseOptions/command.txt` |
| `ipv6/ipv6.c` | `ipv6ParseRoutingHeader` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6ParseRoutingHeader/command.txt` |
| `ipv6/ipv6.c` | `ipv6ProcessPacket` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6ProcessPacket/command.txt` |
| `ipv6/ipv6.c` | `ipv6SendDatagram` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6SendDatagram/command.txt` |
| `ipv6/ipv6.c` | `ipv6SendPacket` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6SendPacket/command.txt` |
| `ipv6/ipv6.c` | `ipv6SetAnycastAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6SetAnycastAddr/command.txt` |
| `ipv6/ipv6.c` | `ipv6SetDefaultRouter` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6SetDefaultRouter/command.txt` |
| `ipv6/ipv6.c` | `ipv6SetGlobalAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6SetGlobalAddr/command.txt` |
| `ipv6/ipv6.c` | `ipv6SetLinkLocalAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6SetLinkLocalAddr/command.txt` |
| `ipv6/ipv6.c` | `ipv6SetMtu` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6SetMtu/command.txt` |
| `ipv6/ipv6.c` | `ipv6SetPrefix` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6SetPrefix/command.txt` |
| `ipv6/ipv6.c` | `ipv6SkipExtensionHeaders` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6SkipExtensionHeaders/command.txt` |
| `ipv6/ipv6.c` | `ipv6StringToAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6.c/ipv6StringToAddr/command.txt` |
| `ipv6/ipv6_frag.c` | `ipv6CheckFragHeaderChain` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_frag.c/ipv6CheckFragHeaderChain/command.txt` |
| `ipv6/ipv6_frag.c` | `ipv6CheckFragOverlap` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_frag.c/ipv6CheckFragOverlap/command.txt` |
| `ipv6/ipv6_frag.c` | `ipv6DropFragDatagram` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_frag.c/ipv6DropFragDatagram/command.txt` |
| `ipv6/ipv6_frag.c` | `ipv6FindHole` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_frag.c/ipv6FindHole/command.txt` |
| `ipv6/ipv6_frag.c` | `ipv6FlushFragQueue` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_frag.c/ipv6FlushFragQueue/command.txt` |
| `ipv6/ipv6_frag.c` | `ipv6FragTick` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_frag.c/ipv6FragTick/command.txt` |
| `ipv6/ipv6_frag.c` | `ipv6FragmentDatagram` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_frag.c/ipv6FragmentDatagram/command.txt` |
| `ipv6/ipv6_frag.c` | `ipv6InsertHole` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_frag.c/ipv6InsertHole/command.txt` |
| `ipv6/ipv6_frag.c` | `ipv6ParseFragmentHeader` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_frag.c/ipv6ParseFragmentHeader/command.txt` |
| `ipv6/ipv6_frag.c` | `ipv6ProcessAtomicFragment` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_frag.c/ipv6ProcessAtomicFragment/command.txt` |
| `ipv6/ipv6_frag.c` | `ipv6SearchFragQueue` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_frag.c/ipv6SearchFragQueue/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6AddAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6AddAddr/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6AddDefaultRouter` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6AddDefaultRouter/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6AddPrefix` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6AddPrefix/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6CheckDestAddr` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6CheckDestAddr/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6ComputeSolicitedNodeAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6ComputeSolicitedNodeAddr/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6FlushAddrList` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6FlushAddrList/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6FlushDefaultRouterList` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6FlushDefaultRouterList/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6FlushPrefixList` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6FlushPrefixList/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6GetAddrScope` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6GetAddrScope/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6GetAddrState` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6GetAddrState/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6GetMulticastAddrScope` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6GetMulticastAddrScope/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6IsAnycastAddr` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6IsAnycastAddr/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6IsLocalHostAddr` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6IsLocalHostAddr/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6IsOnLink` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6IsOnLink/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6IsTentativeAddr` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6IsTentativeAddr/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6RemoveAddr` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6RemoveAddr/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6RemoveDefaultRouter` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6RemoveDefaultRouter/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6RemovePrefix` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6RemovePrefix/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6SelectSourceAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6SelectSourceAddr/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6SetAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6SetAddr/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6UpdateInStats` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6UpdateInStats/command.txt` |
| `ipv6/ipv6_misc.c` | `ipv6UpdateOutStats` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_misc.c/ipv6UpdateOutStats/command.txt` |
| `ipv6/ipv6_multicast.c` | `ipv6AcceptMulticastAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_multicast.c/ipv6AcceptMulticastAddr/command.txt` |
| `ipv6/ipv6_multicast.c` | `ipv6AddSrcAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_multicast.c/ipv6AddSrcAddr/command.txt` |
| `ipv6/ipv6_multicast.c` | `ipv6CompareSrcAddrLists` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_multicast.c/ipv6CompareSrcAddrLists/command.txt` |
| `ipv6/ipv6_multicast.c` | `ipv6CreateMulticastFilterEntry` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_multicast.c/ipv6CreateMulticastFilterEntry/command.txt` |
| `ipv6/ipv6_multicast.c` | `ipv6DeleteMulticastFilterEntry` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_multicast.c/ipv6DeleteMulticastFilterEntry/command.txt` |
| `ipv6/ipv6_multicast.c` | `ipv6DeriveInterfaceState` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_multicast.c/ipv6DeriveInterfaceState/command.txt` |
| `ipv6/ipv6_multicast.c` | `ipv6DropMulticastAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_multicast.c/ipv6DropMulticastAddr/command.txt` |
| `ipv6/ipv6_multicast.c` | `ipv6FindMulticastFilterEntry` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_multicast.c/ipv6FindMulticastFilterEntry/command.txt` |
| `ipv6/ipv6_multicast.c` | `ipv6FindSrcAddr` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_multicast.c/ipv6FindSrcAddr/command.txt` |
| `ipv6/ipv6_multicast.c` | `ipv6JoinMulticastGroup` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_multicast.c/ipv6JoinMulticastGroup/command.txt` |
| `ipv6/ipv6_multicast.c` | `ipv6LeaveMulticastGroup` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_multicast.c/ipv6LeaveMulticastGroup/command.txt` |
| `ipv6/ipv6_multicast.c` | `ipv6MapMulticastAddrToMac` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_multicast.c/ipv6MapMulticastAddrToMac/command.txt` |
| `ipv6/ipv6_multicast.c` | `ipv6MulticastFilter` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_multicast.c/ipv6MulticastFilter/command.txt` |
| `ipv6/ipv6_multicast.c` | `ipv6RemoveSrcAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_multicast.c/ipv6RemoveSrcAddr/command.txt` |
| `ipv6/ipv6_multicast.c` | `ipv6UpdateMulticastFilter` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_multicast.c/ipv6UpdateMulticastFilter/command.txt` |
| `ipv6/ipv6_pmtu.c` | `ipv6GetPathMtu` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_pmtu.c/ipv6GetPathMtu/command.txt` |
| `ipv6/ipv6_pmtu.c` | `ipv6UpdatePathMtu` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_pmtu.c/ipv6UpdatePathMtu/command.txt` |
| `ipv6/ipv6_routing.c` | `ipv6AddRoute` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_routing.c/ipv6AddRoute/command.txt` |
| `ipv6/ipv6_routing.c` | `ipv6DeleteAllRoutes` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_routing.c/ipv6DeleteAllRoutes/command.txt` |
| `ipv6/ipv6_routing.c` | `ipv6DeleteRoute` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_routing.c/ipv6DeleteRoute/command.txt` |
| `ipv6/ipv6_routing.c` | `ipv6ForwardPacket` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ipv6_routing.c/ipv6ForwardPacket/command.txt` |
| `ipv6/ndp.c` | `ndpAddStaticEntry` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp.c/ndpAddStaticEntry/command.txt` |
| `ipv6/ndp.c` | `ndpEnable` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp.c/ndpEnable/command.txt` |
| `ipv6/ndp.c` | `ndpEnqueuePacket` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp.c/ndpEnqueuePacket/command.txt` |
| `ipv6/ndp.c` | `ndpLinkChangeEvent` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp.c/ndpLinkChangeEvent/command.txt` |
| `ipv6/ndp.c` | `ndpProcessNeighborAdv` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp.c/ndpProcessNeighborAdv/command.txt` |
| `ipv6/ndp.c` | `ndpProcessNeighborSol` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp.c/ndpProcessNeighborSol/command.txt` |
| `ipv6/ndp.c` | `ndpProcessRedirect` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp.c/ndpProcessRedirect/command.txt` |
| `ipv6/ndp.c` | `ndpProcessRouterAdv` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp.c/ndpProcessRouterAdv/command.txt` |
| `ipv6/ndp.c` | `ndpRemoveStaticEntry` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp.c/ndpRemoveStaticEntry/command.txt` |
| `ipv6/ndp.c` | `ndpResolve` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp.c/ndpResolve/command.txt` |
| `ipv6/ndp.c` | `ndpSendNeighborAdv` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp.c/ndpSendNeighborAdv/command.txt` |
| `ipv6/ndp.c` | `ndpSendNeighborSol` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp.c/ndpSendNeighborSol/command.txt` |
| `ipv6/ndp.c` | `ndpSendRedirect` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp.c/ndpSendRedirect/command.txt` |
| `ipv6/ndp.c` | `ndpSendRouterSol` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp.c/ndpSendRouterSol/command.txt` |
| `ipv6/ndp.c` | `ndpTick` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp.c/ndpTick/command.txt` |
| `ipv6/ndp_cache.c` | `ndpCreateDestCacheEntry` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_cache.c/ndpCreateDestCacheEntry/command.txt` |
| `ipv6/ndp_cache.c` | `ndpCreateNeighborCacheEntry` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_cache.c/ndpCreateNeighborCacheEntry/command.txt` |
| `ipv6/ndp_cache.c` | `ndpFindDestCacheEntry` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_cache.c/ndpFindDestCacheEntry/command.txt` |
| `ipv6/ndp_cache.c` | `ndpFindNeighborCacheEntry` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_cache.c/ndpFindNeighborCacheEntry/command.txt` |
| `ipv6/ndp_cache.c` | `ndpFlushNeighborCache` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_cache.c/ndpFlushNeighborCache/command.txt` |
| `ipv6/ndp_cache.c` | `ndpFlushQueuedPackets` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_cache.c/ndpFlushQueuedPackets/command.txt` |
| `ipv6/ndp_cache.c` | `ndpSendQueuedPackets` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_cache.c/ndpSendQueuedPackets/command.txt` |
| `ipv6/ndp_cache.c` | `ndpUpdateNeighborCache` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_cache.c/ndpUpdateNeighborCache/command.txt` |
| `ipv6/ndp_misc.c` | `ndpAddOption` | `wall_timeout` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_misc.c/ndpAddOption/command.txt` |
| `ipv6/ndp_misc.c` | `ndpIsFirstHopRouter` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_misc.c/ndpIsFirstHopRouter/command.txt` |
| `ipv6/ndp_misc.c` | `ndpParsePrefixInfoOption` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_misc.c/ndpParsePrefixInfoOption/command.txt` |
| `ipv6/ndp_misc.c` | `ndpSelectDefaultRouter` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_misc.c/ndpSelectDefaultRouter/command.txt` |
| `ipv6/ndp_misc.c` | `ndpSelectNextHop` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_misc.c/ndpSelectNextHop/command.txt` |
| `ipv6/ndp_misc.c` | `ndpUpdateAddrList` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_misc.c/ndpUpdateAddrList/command.txt` |
| `ipv6/ndp_misc.c` | `ndpUpdateDefaultRouterList` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_misc.c/ndpUpdateDefaultRouterList/command.txt` |
| `ipv6/ndp_misc.c` | `ndpUpdateNextHop` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_misc.c/ndpUpdateNextHop/command.txt` |
| `ipv6/ndp_misc.c` | `ndpUpdatePrefixList` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_misc.c/ndpUpdatePrefixList/command.txt` |
| `ipv6/ndp_router_adv.c` | `ndpRouterAdvDeinit` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_router_adv.c/ndpRouterAdvDeinit/command.txt` |
| `ipv6/ndp_router_adv.c` | `ndpRouterAdvInit` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_router_adv.c/ndpRouterAdvInit/command.txt` |
| `ipv6/ndp_router_adv.c` | `ndpRouterAdvStart` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_router_adv.c/ndpRouterAdvStart/command.txt` |
| `ipv6/ndp_router_adv.c` | `ndpRouterAdvStop` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_router_adv.c/ndpRouterAdvStop/command.txt` |
| `ipv6/ndp_router_adv_misc.c` | `ndpProcessRouterSol` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_router_adv_misc.c/ndpProcessRouterSol/command.txt` |
| `ipv6/ndp_router_adv_misc.c` | `ndpRouterAdvLinkChangeEvent` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_router_adv_misc.c/ndpRouterAdvLinkChangeEvent/command.txt` |
| `ipv6/ndp_router_adv_misc.c` | `ndpRouterAdvTick` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_router_adv_misc.c/ndpRouterAdvTick/command.txt` |
| `ipv6/ndp_router_adv_misc.c` | `ndpSendRouterAdv` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__ndp_router_adv_misc.c/ndpSendRouterAdv/command.txt` |
| `ipv6/slaac.c` | `slaacDeinit` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__slaac.c/slaacDeinit/command.txt` |
| `ipv6/slaac.c` | `slaacInit` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__slaac.c/slaacInit/command.txt` |
| `ipv6/slaac.c` | `slaacStart` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__slaac.c/slaacStart/command.txt` |
| `ipv6/slaac.c` | `slaacStop` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__slaac.c/slaacStop/command.txt` |
| `ipv6/slaac_misc.c` | `slaacGenerateLinkLocalAddr` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__slaac_misc.c/slaacGenerateLinkLocalAddr/command.txt` |
| `ipv6/slaac_misc.c` | `slaacLinkChangeEvent` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__slaac_misc.c/slaacLinkChangeEvent/command.txt` |
| `ipv6/slaac_misc.c` | `slaacParsePrefixInfoOption` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__slaac_misc.c/slaacParsePrefixInfoOption/command.txt` |
| `ipv6/slaac_misc.c` | `slaacParseRouterAdv` | `blocked` | `python3 proof/frama-c/gui.py proof/frama-c/codebase/out-eva-local-unresolved-complete/ip/ipv6__slaac_misc.c/slaacParseRouterAdv/command.txt` |
