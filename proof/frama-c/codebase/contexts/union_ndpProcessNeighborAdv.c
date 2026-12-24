#include "ipv6/ndp.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void)
{
 NetInterface interface; NetContext context; NetBuffer1 buffer;
 uint8_t bytes[512]; NetRxAncillary ancillary;
 osMemset(&interface,0,sizeof(interface));osMemset(&context,0,sizeof(context));
 interface.netContext=&context;
 //Retain empty and occupied cache states; addresses and link-layer values are arbitrary.
 interface.ndpContext.neighborCache[0].state=Frama_C_interval(NDP_STATE_NONE,NDP_STATE_PERMANENT);
 Frama_C_make_unknown((char *)&interface.ndpContext.neighborCache[0].ipAddr,sizeof(Ipv6Addr));
 Frama_C_make_unknown((char *)&interface.ndpContext.neighborCache[0].macAddr,sizeof(MacAddr));
 interface.ndpContext.neighborCache[0].isRouter=Frama_C_interval(0,1);
 //Keep duplicate-address detection reachable as well as an empty address list.
 for(unsigned int i=0;i<IPV6_ADDR_LIST_SIZE;i++) {
  interface.ipv6Context.addrList[i].state=Frama_C_interval(IPV6_ADDR_STATE_INVALID,IPV6_ADDR_STATE_DEPRECATED);
  Frama_C_make_unknown((char *)&interface.ipv6Context.addrList[i].addr,sizeof(Ipv6Addr));
 }
 Frama_C_make_unknown((char *)bytes,sizeof(bytes));
 osMemset(&buffer,0,sizeof(buffer));buffer.chunkCount=buffer.maxChunkCount=1;
 buffer.chunk[0].address=bytes;buffer.chunk[0].length=Frama_C_interval(0,sizeof(bytes));buffer.chunk[0].size=sizeof(bytes);
 osMemset(&ancillary,0,sizeof(ancillary));ancillary.ttl=Frama_C_interval(0,255);
 Ipv6PseudoHeader pseudoHeader;
 Frama_C_make_unknown((char *)&pseudoHeader,sizeof(pseudoHeader));
 ndpProcessNeighborAdv(&interface,&pseudoHeader,(NetBuffer *)&buffer,0,&ancillary);
}
