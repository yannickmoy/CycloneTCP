#include "netbios/nbns_common.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void)
{
 NetInterface interface; NetContext context; NetBuffer1 buffer;
 uint8_t bytes[512]; NetRxAncillary ancillary;
 osMemset(&interface,0,sizeof(interface));osMemset(&context,0,sizeof(context));
 interface.netContext=&context;
 //Retain the empty-host case and a configured host that can send responses.
 if(Frama_C_interval(0,1)) osMemcpy(interface.hostname,"PROOF",6);
 interface.ipv4Context.addrList[0].state=Frama_C_interval(IPV4_ADDR_STATE_INVALID,IPV4_ADDR_STATE_VALID);
 Frama_C_make_unknown((char *)&interface.ipv4Context.addrList[0].addr,sizeof(Ipv4Addr));
 interface.ipv4Context.addrList[0].subnetMask=0xFFFFFFFF;
 Frama_C_make_unknown((char *)bytes,sizeof(bytes));
 osMemset(&buffer,0,sizeof(buffer));buffer.chunkCount=buffer.maxChunkCount=1;
 buffer.chunk[0].address=bytes;buffer.chunk[0].length=Frama_C_interval(0,sizeof(bytes));buffer.chunk[0].size=sizeof(bytes);
 osMemset(&ancillary,0,sizeof(ancillary));ancillary.ttl=Frama_C_interval(0,255);
 IpPseudoHeader pseudoHeader;UdpHeader udpHeader;
 osMemset(&pseudoHeader,0,sizeof(pseudoHeader));
 Frama_C_make_unknown((char *)&pseudoHeader.ipv4Data,sizeof(pseudoHeader.ipv4Data));
 pseudoHeader.length=Frama_C_interval(0,sizeof(Ipv6PseudoHeader));
 Frama_C_make_unknown((char *)&udpHeader,sizeof(udpHeader));
 nbnsProcessMessage(&interface,&pseudoHeader,&udpHeader,(NetBuffer *)&buffer,0,&ancillary,NULL);
}
