#include "ipv4/ipv4.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void)
{
 NetInterface interface; NetContext context; NetBuffer1 buffer;
 uint8_t bytes[512]; NetRxAncillary ancillary;
 osMemset(&interface,0,sizeof(interface));osMemset(&context,0,sizeof(context));
 interface.netContext=&context;
 Frama_C_make_unknown((char *)bytes,sizeof(bytes));
 osMemset(&buffer,0,sizeof(buffer));buffer.chunkCount=buffer.maxChunkCount=1;
 buffer.chunk[0].address=bytes;buffer.chunk[0].length=Frama_C_interval(0,sizeof(bytes));buffer.chunk[0].size=sizeof(bytes);
 osMemset(&ancillary,0,sizeof(ancillary));ancillary.ttl=Frama_C_interval(0,255);
 ipv4ProcessDatagram(&interface,(NetBuffer *)&buffer,0,&ancillary);
}
