#include "ipv4/ipv4_misc.c"
_Static_assert(IPV4_ADDR_LIST_SIZE==1 && IPV4_STATS_SUPPORT==ENABLED,"Reviewed classifier capacity and counters");
void proofEvaGeneratedEntry(void) {
{NetInterface interface={0};NetContext context={0};interface.netContext=&context;
interface.ipv4Context.addrList[0].state=(Ipv4AddrState)0;interface.ipv4Context.addrList[0].addr=0;interface.ipv4Context.addrList[0].subnetMask=0;
interface.ipv4IfStats.inBcastPkts=18446744073709551615ULL;context.ipv4SystemStats.inBcastPkts=17;
interface.ipv4IfStats.inMcastPkts=18446744073709551615ULL;context.ipv4SystemStats.inMcastPkts=17;
interface.ipv4IfStats.inMcastOctets=18446744073709551615ULL;context.ipv4SystemStats.inMcastOctets=17;
ipv4UpdateInStats(&interface,IPV4_BROADCAST_ADDR,18446744073709551615ULL);
/*@ assert global_inBcastPkts: interface.ipv4IfStats.inBcastPkts==0 && context.ipv4SystemStats.inBcastPkts==18; */
/*@ assert global_inMcastPkts: interface.ipv4IfStats.inMcastPkts==18446744073709551615ULL && context.ipv4SystemStats.inMcastPkts==17; */
/*@ assert global_inMcastOctets: interface.ipv4IfStats.inMcastOctets==18446744073709551615ULL && context.ipv4SystemStats.inMcastOctets==17; */
/*@ assert global_pointer: interface.netContext==&context; */
/*@ assert global_class_preserved: interface.ipv4Context.addrList[0].addr==0 && interface.ipv4Context.addrList[0].subnetMask==0; */
}
{NetInterface interface={0};NetContext context={0};interface.netContext=&context;
interface.ipv4Context.addrList[0].state=(Ipv4AddrState)0;interface.ipv4Context.addrList[0].addr=0;interface.ipv4Context.addrList[0].subnetMask=0;
interface.ipv4IfStats.inBcastPkts=18446744073709551615ULL;context.ipv4SystemStats.inBcastPkts=17;
interface.ipv4IfStats.inMcastPkts=18446744073709551615ULL;context.ipv4SystemStats.inMcastPkts=17;
interface.ipv4IfStats.inMcastOctets=18446744073709551615ULL;context.ipv4SystemStats.inMcastOctets=17;
ipv4UpdateInStats(&interface,IPV4_ADDR(224,0,0,1),18446744073709551615ULL);
/*@ assert multicast_inBcastPkts: interface.ipv4IfStats.inBcastPkts==18446744073709551615ULL && context.ipv4SystemStats.inBcastPkts==17; */
/*@ assert multicast_inMcastPkts: interface.ipv4IfStats.inMcastPkts==0 && context.ipv4SystemStats.inMcastPkts==18; */
/*@ assert multicast_inMcastOctets: interface.ipv4IfStats.inMcastOctets==18446744073709551614ULL && context.ipv4SystemStats.inMcastOctets==16; */
/*@ assert multicast_pointer: interface.netContext==&context; */
/*@ assert multicast_class_preserved: interface.ipv4Context.addrList[0].addr==0 && interface.ipv4Context.addrList[0].subnetMask==0; */
}
{NetInterface interface={0};NetContext context={0};interface.netContext=&context;
interface.ipv4Context.addrList[0].state=(Ipv4AddrState)0;interface.ipv4Context.addrList[0].addr=0;interface.ipv4Context.addrList[0].subnetMask=0;
interface.ipv4IfStats.inBcastPkts=18446744073709551615ULL;context.ipv4SystemStats.inBcastPkts=17;
interface.ipv4IfStats.inMcastPkts=18446744073709551615ULL;context.ipv4SystemStats.inMcastPkts=17;
interface.ipv4IfStats.inMcastOctets=18446744073709551615ULL;context.ipv4SystemStats.inMcastOctets=17;
ipv4UpdateInStats(&interface,IPV4_ADDR(172,16,0,1),18446744073709551615ULL);
/*@ assert unicast_inBcastPkts: interface.ipv4IfStats.inBcastPkts==18446744073709551615ULL && context.ipv4SystemStats.inBcastPkts==17; */
/*@ assert unicast_inMcastPkts: interface.ipv4IfStats.inMcastPkts==18446744073709551615ULL && context.ipv4SystemStats.inMcastPkts==17; */
/*@ assert unicast_inMcastOctets: interface.ipv4IfStats.inMcastOctets==18446744073709551615ULL && context.ipv4SystemStats.inMcastOctets==17; */
/*@ assert unicast_pointer: interface.netContext==&context; */
/*@ assert unicast_class_preserved: interface.ipv4Context.addrList[0].addr==0 && interface.ipv4Context.addrList[0].subnetMask==0; */
}
{NetInterface interface={0};NetContext context={0};interface.netContext=&context;
interface.ipv4Context.addrList[0].state=(Ipv4AddrState)4294967295U;interface.ipv4Context.addrList[0].addr=IPV4_ADDR(10,0,0,1);interface.ipv4Context.addrList[0].subnetMask=IPV4_ADDR(255,0,255,0);
interface.ipv4IfStats.inBcastPkts=18446744073709551615ULL;context.ipv4SystemStats.inBcastPkts=17;
interface.ipv4IfStats.inMcastPkts=18446744073709551615ULL;context.ipv4SystemStats.inMcastPkts=17;
interface.ipv4IfStats.inMcastOctets=18446744073709551615ULL;context.ipv4SystemStats.inMcastOctets=17;
ipv4UpdateInStats(&interface,IPV4_ADDR(10,255,0,255),18446744073709551615ULL);
/*@ assert directed_inBcastPkts: interface.ipv4IfStats.inBcastPkts==0 && context.ipv4SystemStats.inBcastPkts==18; */
/*@ assert directed_inMcastPkts: interface.ipv4IfStats.inMcastPkts==18446744073709551615ULL && context.ipv4SystemStats.inMcastPkts==17; */
/*@ assert directed_inMcastOctets: interface.ipv4IfStats.inMcastOctets==18446744073709551615ULL && context.ipv4SystemStats.inMcastOctets==17; */
/*@ assert directed_pointer: interface.netContext==&context; */
/*@ assert directed_class_preserved: interface.ipv4Context.addrList[0].addr==IPV4_ADDR(10,0,0,1) && interface.ipv4Context.addrList[0].subnetMask==IPV4_ADDR(255,0,255,0); */
}
{NetInterface interface={0};NetContext context={0};interface.netContext=&context;
interface.ipv4Context.addrList[0].state=(Ipv4AddrState)IPV4_ADDR_STATE_TENTATIVE;interface.ipv4Context.addrList[0].addr=IPV4_ADDR(10,0,0,1);interface.ipv4Context.addrList[0].subnetMask=IPV4_BROADCAST_ADDR;
interface.ipv4IfStats.inBcastPkts=18446744073709551615ULL;context.ipv4SystemStats.inBcastPkts=17;
interface.ipv4IfStats.inMcastPkts=18446744073709551615ULL;context.ipv4SystemStats.inMcastPkts=17;
interface.ipv4IfStats.inMcastOctets=18446744073709551615ULL;context.ipv4SystemStats.inMcastOctets=17;
ipv4UpdateInStats(&interface,IPV4_ADDR(10,0,0,1),18446744073709551615ULL);
/*@ assert hostmask_inBcastPkts: interface.ipv4IfStats.inBcastPkts==18446744073709551615ULL && context.ipv4SystemStats.inBcastPkts==17; */
/*@ assert hostmask_inMcastPkts: interface.ipv4IfStats.inMcastPkts==18446744073709551615ULL && context.ipv4SystemStats.inMcastPkts==17; */
/*@ assert hostmask_inMcastOctets: interface.ipv4IfStats.inMcastOctets==18446744073709551615ULL && context.ipv4SystemStats.inMcastOctets==17; */
/*@ assert hostmask_pointer: interface.netContext==&context; */
/*@ assert hostmask_class_preserved: interface.ipv4Context.addrList[0].addr==IPV4_ADDR(10,0,0,1) && interface.ipv4Context.addrList[0].subnetMask==IPV4_BROADCAST_ADDR; */
}

}
