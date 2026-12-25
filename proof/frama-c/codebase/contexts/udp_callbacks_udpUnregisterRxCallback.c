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
 error=udpUnregisterRxCallback(NULL,port);
 /*@ assert null_interface: error==ERROR_INVALID_PARAMETER; */
 context.udpCallbackTable[0].callback=NULL;
 context.udpCallbackTable[1].callback=NULL;
 context.udpCallbackTable[2].callback=NULL;
 context.udpCallbackTable[3].callback=NULL;
 context.udpCallbackTable[4].callback=NULL;
 context.udpCallbackTable[5].callback=NULL;
 context.udpCallbackTable[6].callback=NULL;
 context.udpCallbackTable[7].callback=NULL;
 context.udpCallbackTable[8].callback=NULL;
 context.udpCallbackTable[9].callback=NULL;
 context.udpCallbackTable[10].callback=NULL;
 context.udpCallbackTable[11].callback=NULL;
 context.udpCallbackTable[12].callback=NULL;
 context.udpCallbackTable[13].callback=NULL;
 context.udpCallbackTable[14].callback=NULL;
 context.udpCallbackTable[15].callback=NULL;
 context.udpCallbackTable[16].callback=NULL;
 context.udpCallbackTable[17].callback=NULL;
 context.udpCallbackTable[18].callback=NULL;
 context.udpCallbackTable[19].callback=NULL;
 error=udpUnregisterRxCallback(&iface,port);
 /*@ assert empty: error==ERROR_FAILURE; */
 /*@ assert inactive_unwritten: !\initialized(&context.udpCallbackTable[0].port) && !\initialized(&context.udpCallbackTable[0].interface) && !\initialized(&context.udpCallbackTable[19].param); */
 context.udpCallbackTable[0].callback=proofUdpCbA;context.udpCallbackTable[0].port=port;context.udpCallbackTable[0].interface=&iface;
 context.udpCallbackTable[1].callback=proofUdpCbA;context.udpCallbackTable[1].port=port;context.udpCallbackTable[1].interface=&other;
 context.udpCallbackTable[2].callback=proofUdpCbA;context.udpCallbackTable[2].port=port;context.udpCallbackTable[2].interface=&other;
 context.udpCallbackTable[3].callback=proofUdpCbA;context.udpCallbackTable[3].port=port;context.udpCallbackTable[3].interface=&other;
 context.udpCallbackTable[4].callback=proofUdpCbA;context.udpCallbackTable[4].port=port;context.udpCallbackTable[4].interface=&other;
 context.udpCallbackTable[5].callback=proofUdpCbA;context.udpCallbackTable[5].port=port;context.udpCallbackTable[5].interface=&other;
 context.udpCallbackTable[6].callback=proofUdpCbA;context.udpCallbackTable[6].port=port;context.udpCallbackTable[6].interface=&other;
 context.udpCallbackTable[7].callback=proofUdpCbA;context.udpCallbackTable[7].port=port;context.udpCallbackTable[7].interface=&other;
 context.udpCallbackTable[8].callback=proofUdpCbA;context.udpCallbackTable[8].port=port;context.udpCallbackTable[8].interface=&other;
 context.udpCallbackTable[9].callback=proofUdpCbA;context.udpCallbackTable[9].port=port;context.udpCallbackTable[9].interface=&other;
 context.udpCallbackTable[10].callback=proofUdpCbA;context.udpCallbackTable[10].port=port;context.udpCallbackTable[10].interface=&iface;
 context.udpCallbackTable[11].callback=proofUdpCbA;context.udpCallbackTable[11].port=port;context.udpCallbackTable[11].interface=&other;
 context.udpCallbackTable[12].callback=proofUdpCbA;context.udpCallbackTable[12].port=port;context.udpCallbackTable[12].interface=&other;
 context.udpCallbackTable[13].callback=proofUdpCbA;context.udpCallbackTable[13].port=port;context.udpCallbackTable[13].interface=&other;
 context.udpCallbackTable[14].callback=proofUdpCbA;context.udpCallbackTable[14].port=port;context.udpCallbackTable[14].interface=&other;
 context.udpCallbackTable[15].callback=proofUdpCbA;context.udpCallbackTable[15].port=port;context.udpCallbackTable[15].interface=&other;
 context.udpCallbackTable[16].callback=proofUdpCbA;context.udpCallbackTable[16].port=port;context.udpCallbackTable[16].interface=&other;
 context.udpCallbackTable[17].callback=proofUdpCbA;context.udpCallbackTable[17].port=port;context.udpCallbackTable[17].interface=&other;
 context.udpCallbackTable[18].callback=proofUdpCbA;context.udpCallbackTable[18].port=port;context.udpCallbackTable[18].interface=&other;
 context.udpCallbackTable[19].callback=proofUdpCbA;context.udpCallbackTable[19].port=port;context.udpCallbackTable[19].interface=&iface;
 error=udpUnregisterRxCallback(&iface,port);
 /*@ assert matched: error==NO_ERROR; */
 /*@ assert removed_0: context.udpCallbackTable[0].callback==\null && \initialized(&context.udpCallbackTable[0].callback); */
 /*@ assert removed_10: context.udpCallbackTable[10].callback==\null && \initialized(&context.udpCallbackTable[10].callback); */
 /*@ assert removed_19: context.udpCallbackTable[19].callback==\null && \initialized(&context.udpCallbackTable[19].callback); */
 /*@ assert other_interface: context.udpCallbackTable[1].callback==proofUdpCbA && context.udpCallbackTable[1].interface==&other && context.udpCallbackTable[1].port==port; */
 error=udpUnregisterRxCallback(&iface,port);
 /*@ assert repeat_miss: error==ERROR_FAILURE; */
 context.udpCallbackTable[0].callback=proofUdpCbB;context.udpCallbackTable[0].port=53;context.udpCallbackTable[0].interface=&iface;
 context.udpCallbackTable[1].callback=proofUdpCbB;context.udpCallbackTable[1].port=53;context.udpCallbackTable[1].interface=&iface;
 context.udpCallbackTable[2].callback=proofUdpCbB;context.udpCallbackTable[2].port=53;context.udpCallbackTable[2].interface=&iface;
 context.udpCallbackTable[3].callback=proofUdpCbB;context.udpCallbackTable[3].port=53;context.udpCallbackTable[3].interface=&iface;
 context.udpCallbackTable[4].callback=proofUdpCbB;context.udpCallbackTable[4].port=53;context.udpCallbackTable[4].interface=&iface;
 context.udpCallbackTable[5].callback=proofUdpCbB;context.udpCallbackTable[5].port=53;context.udpCallbackTable[5].interface=&iface;
 context.udpCallbackTable[6].callback=proofUdpCbB;context.udpCallbackTable[6].port=53;context.udpCallbackTable[6].interface=&iface;
 context.udpCallbackTable[7].callback=proofUdpCbB;context.udpCallbackTable[7].port=53;context.udpCallbackTable[7].interface=&iface;
 context.udpCallbackTable[8].callback=proofUdpCbB;context.udpCallbackTable[8].port=53;context.udpCallbackTable[8].interface=&iface;
 context.udpCallbackTable[9].callback=proofUdpCbB;context.udpCallbackTable[9].port=53;context.udpCallbackTable[9].interface=&iface;
 context.udpCallbackTable[10].callback=proofUdpCbB;context.udpCallbackTable[10].port=53;context.udpCallbackTable[10].interface=&iface;
 context.udpCallbackTable[11].callback=proofUdpCbB;context.udpCallbackTable[11].port=53;context.udpCallbackTable[11].interface=&iface;
 context.udpCallbackTable[12].callback=proofUdpCbB;context.udpCallbackTable[12].port=53;context.udpCallbackTable[12].interface=&iface;
 context.udpCallbackTable[13].callback=proofUdpCbB;context.udpCallbackTable[13].port=53;context.udpCallbackTable[13].interface=&iface;
 context.udpCallbackTable[14].callback=proofUdpCbB;context.udpCallbackTable[14].port=53;context.udpCallbackTable[14].interface=&iface;
 context.udpCallbackTable[15].callback=proofUdpCbB;context.udpCallbackTable[15].port=53;context.udpCallbackTable[15].interface=&iface;
 context.udpCallbackTable[16].callback=proofUdpCbB;context.udpCallbackTable[16].port=53;context.udpCallbackTable[16].interface=&iface;
 context.udpCallbackTable[17].callback=proofUdpCbB;context.udpCallbackTable[17].port=53;context.udpCallbackTable[17].interface=&iface;
 context.udpCallbackTable[18].callback=proofUdpCbB;context.udpCallbackTable[18].port=53;context.udpCallbackTable[18].interface=&iface;
 context.udpCallbackTable[19].callback=proofUdpCbB;context.udpCallbackTable[19].port=53;context.udpCallbackTable[19].interface=&iface;
 error=udpUnregisterRxCallback(&iface,54);
 /*@ assert port_miss: error==ERROR_FAILURE; */
 /*@ assert retained: \forall integer k; 0<=k<20 ==> context.udpCallbackTable[k].callback==proofUdpCbB; */
 /*@ assert param_unwritten: !\initialized(&context.udpCallbackTable[0].param) && !\initialized(&context.udpCallbackTable[19].param); */
 /*@ assert context_frame: !\initialized(&context.running) && !\initialized(&context.timestamp); */
 /*@ assert opaque_unwritten: !\initialized(&opaque[0]) && !\initialized(&opaque[1]); */
}
