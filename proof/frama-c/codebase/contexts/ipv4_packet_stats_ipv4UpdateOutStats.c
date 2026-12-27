#include "ipv4/ipv4_misc.c"
_Static_assert(IPV4_ADDR_LIST_SIZE==1 && IPV4_STATS_SUPPORT==ENABLED,"Reviewed classifier capacity and counters");
void proofEvaGeneratedEntry(void) {
{NetInterface interface={0};NetContext context={0};interface.netContext=&context;
interface.ipv4Context.addrList[0].state=(Ipv4AddrState)0;interface.ipv4Context.addrList[0].addr=0;interface.ipv4Context.addrList[0].subnetMask=0;
interface.ipv4IfStats.outBcastPkts=18446744073709551615ULL;context.ipv4SystemStats.outBcastPkts=17;
interface.ipv4IfStats.outMcastPkts=18446744073709551615ULL;context.ipv4SystemStats.outMcastPkts=17;
interface.ipv4IfStats.outMcastOctets=18446744073709551615ULL;context.ipv4SystemStats.outMcastOctets=17;
interface.ipv4IfStats.outTransmits=18446744073709551615ULL;context.ipv4SystemStats.outTransmits=17;
interface.ipv4IfStats.outOctets=18446744073709551615ULL;context.ipv4SystemStats.outOctets=17;
ipv4UpdateOutStats(&interface,IPV4_BROADCAST_ADDR,18446744073709551615ULL);
/*@ assert global_outBcastPkts: interface.ipv4IfStats.outBcastPkts==0 && context.ipv4SystemStats.outBcastPkts==18; */
/*@ assert global_outMcastPkts: interface.ipv4IfStats.outMcastPkts==18446744073709551615ULL && context.ipv4SystemStats.outMcastPkts==17; */
/*@ assert global_outMcastOctets: interface.ipv4IfStats.outMcastOctets==18446744073709551615ULL && context.ipv4SystemStats.outMcastOctets==17; */
/*@ assert global_outTransmits: interface.ipv4IfStats.outTransmits==0 && context.ipv4SystemStats.outTransmits==18; */
/*@ assert global_outOctets: interface.ipv4IfStats.outOctets==18446744073709551614ULL && context.ipv4SystemStats.outOctets==16; */
/*@ assert global_pointer: interface.netContext==&context; */
/*@ assert global_class_preserved: interface.ipv4Context.addrList[0].addr==0 && interface.ipv4Context.addrList[0].subnetMask==0; */
}
{NetInterface interface={0};NetContext context={0};interface.netContext=&context;
interface.ipv4Context.addrList[0].state=(Ipv4AddrState)0;interface.ipv4Context.addrList[0].addr=0;interface.ipv4Context.addrList[0].subnetMask=0;
interface.ipv4IfStats.outBcastPkts=18446744073709551615ULL;context.ipv4SystemStats.outBcastPkts=17;
interface.ipv4IfStats.outMcastPkts=18446744073709551615ULL;context.ipv4SystemStats.outMcastPkts=17;
interface.ipv4IfStats.outMcastOctets=18446744073709551615ULL;context.ipv4SystemStats.outMcastOctets=17;
interface.ipv4IfStats.outTransmits=18446744073709551615ULL;context.ipv4SystemStats.outTransmits=17;
interface.ipv4IfStats.outOctets=18446744073709551615ULL;context.ipv4SystemStats.outOctets=17;
ipv4UpdateOutStats(&interface,IPV4_ADDR(224,0,0,1),18446744073709551615ULL);
/*@ assert multicast_outBcastPkts: interface.ipv4IfStats.outBcastPkts==18446744073709551615ULL && context.ipv4SystemStats.outBcastPkts==17; */
/*@ assert multicast_outMcastPkts: interface.ipv4IfStats.outMcastPkts==0 && context.ipv4SystemStats.outMcastPkts==18; */
/*@ assert multicast_outMcastOctets: interface.ipv4IfStats.outMcastOctets==18446744073709551614ULL && context.ipv4SystemStats.outMcastOctets==16; */
/*@ assert multicast_outTransmits: interface.ipv4IfStats.outTransmits==0 && context.ipv4SystemStats.outTransmits==18; */
/*@ assert multicast_outOctets: interface.ipv4IfStats.outOctets==18446744073709551614ULL && context.ipv4SystemStats.outOctets==16; */
/*@ assert multicast_pointer: interface.netContext==&context; */
/*@ assert multicast_class_preserved: interface.ipv4Context.addrList[0].addr==0 && interface.ipv4Context.addrList[0].subnetMask==0; */
}
{NetInterface interface={0};NetContext context={0};interface.netContext=&context;
interface.ipv4Context.addrList[0].state=(Ipv4AddrState)0;interface.ipv4Context.addrList[0].addr=0;interface.ipv4Context.addrList[0].subnetMask=0;
interface.ipv4IfStats.outBcastPkts=18446744073709551615ULL;context.ipv4SystemStats.outBcastPkts=17;
interface.ipv4IfStats.outMcastPkts=18446744073709551615ULL;context.ipv4SystemStats.outMcastPkts=17;
interface.ipv4IfStats.outMcastOctets=18446744073709551615ULL;context.ipv4SystemStats.outMcastOctets=17;
interface.ipv4IfStats.outTransmits=18446744073709551615ULL;context.ipv4SystemStats.outTransmits=17;
interface.ipv4IfStats.outOctets=18446744073709551615ULL;context.ipv4SystemStats.outOctets=17;
ipv4UpdateOutStats(&interface,IPV4_ADDR(172,16,0,1),18446744073709551615ULL);
/*@ assert unicast_outBcastPkts: interface.ipv4IfStats.outBcastPkts==18446744073709551615ULL && context.ipv4SystemStats.outBcastPkts==17; */
/*@ assert unicast_outMcastPkts: interface.ipv4IfStats.outMcastPkts==18446744073709551615ULL && context.ipv4SystemStats.outMcastPkts==17; */
/*@ assert unicast_outMcastOctets: interface.ipv4IfStats.outMcastOctets==18446744073709551615ULL && context.ipv4SystemStats.outMcastOctets==17; */
/*@ assert unicast_outTransmits: interface.ipv4IfStats.outTransmits==0 && context.ipv4SystemStats.outTransmits==18; */
/*@ assert unicast_outOctets: interface.ipv4IfStats.outOctets==18446744073709551614ULL && context.ipv4SystemStats.outOctets==16; */
/*@ assert unicast_pointer: interface.netContext==&context; */
/*@ assert unicast_class_preserved: interface.ipv4Context.addrList[0].addr==0 && interface.ipv4Context.addrList[0].subnetMask==0; */
}
{NetInterface interface={0};NetContext context={0};interface.netContext=&context;
interface.ipv4Context.addrList[0].state=(Ipv4AddrState)4294967295U;interface.ipv4Context.addrList[0].addr=IPV4_ADDR(10,0,0,1);interface.ipv4Context.addrList[0].subnetMask=IPV4_ADDR(255,0,255,0);
interface.ipv4IfStats.outBcastPkts=18446744073709551615ULL;context.ipv4SystemStats.outBcastPkts=17;
interface.ipv4IfStats.outMcastPkts=18446744073709551615ULL;context.ipv4SystemStats.outMcastPkts=17;
interface.ipv4IfStats.outMcastOctets=18446744073709551615ULL;context.ipv4SystemStats.outMcastOctets=17;
interface.ipv4IfStats.outTransmits=18446744073709551615ULL;context.ipv4SystemStats.outTransmits=17;
interface.ipv4IfStats.outOctets=18446744073709551615ULL;context.ipv4SystemStats.outOctets=17;
ipv4UpdateOutStats(&interface,IPV4_ADDR(10,255,0,255),18446744073709551615ULL);
/*@ assert directed_outBcastPkts: interface.ipv4IfStats.outBcastPkts==0 && context.ipv4SystemStats.outBcastPkts==18; */
/*@ assert directed_outMcastPkts: interface.ipv4IfStats.outMcastPkts==18446744073709551615ULL && context.ipv4SystemStats.outMcastPkts==17; */
/*@ assert directed_outMcastOctets: interface.ipv4IfStats.outMcastOctets==18446744073709551615ULL && context.ipv4SystemStats.outMcastOctets==17; */
/*@ assert directed_outTransmits: interface.ipv4IfStats.outTransmits==0 && context.ipv4SystemStats.outTransmits==18; */
/*@ assert directed_outOctets: interface.ipv4IfStats.outOctets==18446744073709551614ULL && context.ipv4SystemStats.outOctets==16; */
/*@ assert directed_pointer: interface.netContext==&context; */
/*@ assert directed_class_preserved: interface.ipv4Context.addrList[0].addr==IPV4_ADDR(10,0,0,1) && interface.ipv4Context.addrList[0].subnetMask==IPV4_ADDR(255,0,255,0); */
}
{NetInterface interface={0};NetContext context={0};interface.netContext=&context;
interface.ipv4Context.addrList[0].state=(Ipv4AddrState)IPV4_ADDR_STATE_TENTATIVE;interface.ipv4Context.addrList[0].addr=IPV4_ADDR(10,0,0,1);interface.ipv4Context.addrList[0].subnetMask=IPV4_BROADCAST_ADDR;
interface.ipv4IfStats.outBcastPkts=18446744073709551615ULL;context.ipv4SystemStats.outBcastPkts=17;
interface.ipv4IfStats.outMcastPkts=18446744073709551615ULL;context.ipv4SystemStats.outMcastPkts=17;
interface.ipv4IfStats.outMcastOctets=18446744073709551615ULL;context.ipv4SystemStats.outMcastOctets=17;
interface.ipv4IfStats.outTransmits=18446744073709551615ULL;context.ipv4SystemStats.outTransmits=17;
interface.ipv4IfStats.outOctets=18446744073709551615ULL;context.ipv4SystemStats.outOctets=17;
ipv4UpdateOutStats(&interface,IPV4_ADDR(10,0,0,1),18446744073709551615ULL);
/*@ assert hostmask_outBcastPkts: interface.ipv4IfStats.outBcastPkts==18446744073709551615ULL && context.ipv4SystemStats.outBcastPkts==17; */
/*@ assert hostmask_outMcastPkts: interface.ipv4IfStats.outMcastPkts==18446744073709551615ULL && context.ipv4SystemStats.outMcastPkts==17; */
/*@ assert hostmask_outMcastOctets: interface.ipv4IfStats.outMcastOctets==18446744073709551615ULL && context.ipv4SystemStats.outMcastOctets==17; */
/*@ assert hostmask_outTransmits: interface.ipv4IfStats.outTransmits==0 && context.ipv4SystemStats.outTransmits==18; */
/*@ assert hostmask_outOctets: interface.ipv4IfStats.outOctets==18446744073709551614ULL && context.ipv4SystemStats.outOctets==16; */
/*@ assert hostmask_pointer: interface.netContext==&context; */
/*@ assert hostmask_class_preserved: interface.ipv4Context.addrList[0].addr==IPV4_ADDR(10,0,0,1) && interface.ipv4Context.addrList[0].subnetMask==IPV4_BROADCAST_ADDR; */
}

}
