#include "core/udp.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(UDP_SUPPORT==ENABLED && UDP_CALLBACK_TABLE_SIZE==20,"Reviewed active profile");
static void proofUdpCbA(NetInterface *,const IpPseudoHeader *,const UdpHeader *,const NetBuffer *,size_t,const NetRxAncillary *,void *);
static void proofUdpCbB(NetInterface *,const IpPseudoHeader *,const UdpHeader *,const NetBuffer *,size_t,const NetRxAncillary *,void *);
void proofEvaGeneratedEntry(void) {
 NetContext context;NetInterface iface,unused,other;char_t opaque[2];
 uint16_t port=(uint16_t)Frama_C_interval(0,65535);
 error_t error;iface.netContext=&context;
 error=udpRegisterRxCallback(NULL,port,proofUdpCbA,NULL);
 /*@ assert null_interface: error==ERROR_INVALID_PARAMETER; */
 error=udpRegisterRxCallback(&unused,port,NULL,NULL);
 /*@ assert null_callback: error==ERROR_INVALID_PARAMETER; */
 /*@ assert unused_interface: !\initialized(&unused.netContext); */
 context.udpCallbackTable[0].callback=NULL;
 error=udpRegisterRxCallback(&iface,port,proofUdpCbB,NULL);
 /*@ assert success_0: error==NO_ERROR; */
 /*@ assert values_0: context.udpCallbackTable[0].interface==&iface && context.udpCallbackTable[0].port==port && context.udpCallbackTable[0].callback==proofUdpCbB && context.udpCallbackTable[0].param==\null; */
 /*@ assert initialized_0: \initialized(&context.udpCallbackTable[0].interface) && \initialized(&context.udpCallbackTable[0].port) && \initialized(&context.udpCallbackTable[0].callback) && \initialized(&context.udpCallbackTable[0].param); */
 /*@ assert suffix_unwritten_0: !\initialized(&context.udpCallbackTable[1].callback) && !\initialized(&context.udpCallbackTable[1].port); */
 context.udpCallbackTable[0].callback=proofUdpCbA;
 context.udpCallbackTable[1].callback=proofUdpCbA;
 context.udpCallbackTable[2].callback=proofUdpCbA;
 context.udpCallbackTable[3].callback=proofUdpCbA;
 context.udpCallbackTable[4].callback=proofUdpCbA;
 context.udpCallbackTable[5].callback=proofUdpCbA;
 context.udpCallbackTable[6].callback=proofUdpCbA;
 context.udpCallbackTable[7].callback=proofUdpCbA;
 context.udpCallbackTable[8].callback=proofUdpCbA;
 context.udpCallbackTable[9].callback=proofUdpCbA;
 context.udpCallbackTable[10].callback=NULL;
 error=udpRegisterRxCallback(&iface,port,proofUdpCbB,opaque);
 /*@ assert success_10: error==NO_ERROR; */
 /*@ assert values_10: context.udpCallbackTable[10].interface==&iface && context.udpCallbackTable[10].port==port && context.udpCallbackTable[10].callback==proofUdpCbB && context.udpCallbackTable[10].param==opaque; */
 /*@ assert initialized_10: \initialized(&context.udpCallbackTable[10].interface) && \initialized(&context.udpCallbackTable[10].port) && \initialized(&context.udpCallbackTable[10].callback) && \initialized(&context.udpCallbackTable[10].param); */
 /*@ assert suffix_unwritten_10: !\initialized(&context.udpCallbackTable[11].callback) && !\initialized(&context.udpCallbackTable[11].port); */
 context.udpCallbackTable[0].callback=proofUdpCbA;
 context.udpCallbackTable[1].callback=proofUdpCbA;
 context.udpCallbackTable[2].callback=proofUdpCbA;
 context.udpCallbackTable[3].callback=proofUdpCbA;
 context.udpCallbackTable[4].callback=proofUdpCbA;
 context.udpCallbackTable[5].callback=proofUdpCbA;
 context.udpCallbackTable[6].callback=proofUdpCbA;
 context.udpCallbackTable[7].callback=proofUdpCbA;
 context.udpCallbackTable[8].callback=proofUdpCbA;
 context.udpCallbackTable[9].callback=proofUdpCbA;
 context.udpCallbackTable[10].callback=proofUdpCbA;
 context.udpCallbackTable[11].callback=proofUdpCbA;
 context.udpCallbackTable[12].callback=proofUdpCbA;
 context.udpCallbackTable[13].callback=proofUdpCbA;
 context.udpCallbackTable[14].callback=proofUdpCbA;
 context.udpCallbackTable[15].callback=proofUdpCbA;
 context.udpCallbackTable[16].callback=proofUdpCbA;
 context.udpCallbackTable[17].callback=proofUdpCbA;
 context.udpCallbackTable[18].callback=proofUdpCbA;
 context.udpCallbackTable[19].callback=NULL;
 error=udpRegisterRxCallback(&iface,port,proofUdpCbB,opaque+2);
 /*@ assert success_19: error==NO_ERROR; */
 /*@ assert values_19: context.udpCallbackTable[19].interface==&iface && context.udpCallbackTable[19].port==port && context.udpCallbackTable[19].callback==proofUdpCbB && context.udpCallbackTable[19].param==opaque+2; */
 /*@ assert initialized_19: \initialized(&context.udpCallbackTable[19].interface) && \initialized(&context.udpCallbackTable[19].port) && \initialized(&context.udpCallbackTable[19].callback) && \initialized(&context.udpCallbackTable[19].param); */
 context.udpCallbackTable[0].callback=proofUdpCbA;
 context.udpCallbackTable[1].callback=proofUdpCbA;
 context.udpCallbackTable[2].callback=proofUdpCbA;
 context.udpCallbackTable[3].callback=proofUdpCbA;
 context.udpCallbackTable[4].callback=proofUdpCbA;
 context.udpCallbackTable[5].callback=proofUdpCbA;
 context.udpCallbackTable[6].callback=proofUdpCbA;
 context.udpCallbackTable[7].callback=proofUdpCbA;
 context.udpCallbackTable[8].callback=proofUdpCbA;
 context.udpCallbackTable[9].callback=proofUdpCbA;
 context.udpCallbackTable[10].callback=proofUdpCbA;
 context.udpCallbackTable[11].callback=proofUdpCbA;
 context.udpCallbackTable[12].callback=proofUdpCbA;
 context.udpCallbackTable[13].callback=proofUdpCbA;
 context.udpCallbackTable[14].callback=proofUdpCbA;
 context.udpCallbackTable[15].callback=proofUdpCbA;
 context.udpCallbackTable[16].callback=proofUdpCbA;
 context.udpCallbackTable[17].callback=proofUdpCbA;
 context.udpCallbackTable[18].callback=proofUdpCbA;
 context.udpCallbackTable[19].callback=proofUdpCbA;
 error=udpRegisterRxCallback(&iface,port,proofUdpCbB,opaque);
 /*@ assert full: error==ERROR_OUT_OF_RESOURCES; */
 /*@ assert full_callbacks: \forall integer k; 0<=k<20 ==> context.udpCallbackTable[k].callback==proofUdpCbA; */
 /*@ assert context_frame: !\initialized(&context.running) && !\initialized(&context.timestamp); */
 /*@ assert opaque_unwritten: !\initialized(&opaque[0]) && !\initialized(&opaque[1]); */
}
