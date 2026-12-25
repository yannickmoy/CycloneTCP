#include "core/udp.c"
#include <__fc_builtin.h>
#include <stdint.h>
static void proofUdpCallback(NetInterface *interface, const IpPseudoHeader *pseudoHeader,
 const UdpHeader *header, const NetBuffer *buffer, size_t offset,
 const NetRxAncillary *ancillary, void *param);
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left; NetContext context; uint32_t right;} box;
 NetContext *context=&box.context;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint16_t port=Frama_C_interval(0,65535);
 bool_t used;
 box.left=marker;box.right=marker;
#if SOCKET_MAX_COUNT != 16 || UDP_CALLBACK_TABLE_SIZE != 20
#error Replay context expects the recorded default table capacities
#endif
 context->socketTable[0].type=SOCKET_TYPE_STREAM;
 context->socketTable[1].type=SOCKET_TYPE_STREAM;
 context->socketTable[2].type=SOCKET_TYPE_STREAM;
 context->socketTable[3].type=SOCKET_TYPE_STREAM;
 context->socketTable[4].type=SOCKET_TYPE_STREAM;
 context->socketTable[5].type=SOCKET_TYPE_STREAM;
 context->socketTable[6].type=SOCKET_TYPE_STREAM;
 context->socketTable[7].type=SOCKET_TYPE_STREAM;
 context->socketTable[8].type=SOCKET_TYPE_STREAM;
 context->socketTable[9].type=SOCKET_TYPE_STREAM;
 context->socketTable[10].type=SOCKET_TYPE_STREAM;
 context->socketTable[11].type=SOCKET_TYPE_STREAM;
 context->socketTable[12].type=SOCKET_TYPE_STREAM;
 context->socketTable[13].type=SOCKET_TYPE_STREAM;
 context->socketTable[14].type=SOCKET_TYPE_STREAM;
 context->socketTable[15].type=SOCKET_TYPE_STREAM;
 context->udpCallbackTable[0].callback=NULL;
 context->udpCallbackTable[1].callback=NULL;
 context->udpCallbackTable[2].callback=NULL;
 context->udpCallbackTable[3].callback=NULL;
 context->udpCallbackTable[4].callback=NULL;
 context->udpCallbackTable[5].callback=NULL;
 context->udpCallbackTable[6].callback=NULL;
 context->udpCallbackTable[7].callback=NULL;
 context->udpCallbackTable[8].callback=NULL;
 context->udpCallbackTable[9].callback=NULL;
 context->udpCallbackTable[10].callback=NULL;
 context->udpCallbackTable[11].callback=NULL;
 context->udpCallbackTable[12].callback=NULL;
 context->udpCallbackTable[13].callback=NULL;
 context->udpCallbackTable[14].callback=NULL;
 context->udpCallbackTable[15].callback=NULL;
 context->udpCallbackTable[16].callback=NULL;
 context->udpCallbackTable[17].callback=NULL;
 context->udpCallbackTable[18].callback=NULL;
 context->udpCallbackTable[19].callback=NULL;
 /*@ assert unused_socket_ports: \forall integer j; 0<=j<SOCKET_MAX_COUNT ==> !\initialized(&context->socketTable[j].localPort); */
 /*@ assert unused_callback_ports: \forall integer j; 0<=j<UDP_CALLBACK_TABLE_SIZE ==> !\initialized(&context->udpCallbackTable[j].port); */
 used=udpIsPortInUse(context,port);
 /*@ assert empty: used==FALSE; */
 /*@ assert unused_socket_ports_preserved: \forall integer j; 0<=j<SOCKET_MAX_COUNT ==> !\initialized(&context->socketTable[j].localPort); */
 /*@ assert unused_callback_ports_preserved: \forall integer j; 0<=j<UDP_CALLBACK_TABLE_SIZE ==> !\initialized(&context->udpCallbackTable[j].port); */
 context->socketTable[0].localPort=0;
 context->socketTable[1].localPort=0;
 context->socketTable[2].localPort=0;
 context->socketTable[3].localPort=0;
 context->socketTable[4].localPort=0;
 context->socketTable[5].localPort=0;
 context->socketTable[6].localPort=0;
 context->socketTable[7].localPort=0;
 context->socketTable[8].localPort=0;
 context->socketTable[9].localPort=0;
 context->socketTable[10].localPort=0;
 context->socketTable[11].localPort=0;
 context->socketTable[12].localPort=0;
 context->socketTable[13].localPort=0;
 context->socketTable[14].localPort=0;
 context->socketTable[15].localPort=0;
 context->udpCallbackTable[0].port=0;
 context->udpCallbackTable[1].port=0;
 context->udpCallbackTable[2].port=0;
 context->udpCallbackTable[3].port=0;
 context->udpCallbackTable[4].port=0;
 context->udpCallbackTable[5].port=0;
 context->udpCallbackTable[6].port=0;
 context->udpCallbackTable[7].port=0;
 context->udpCallbackTable[8].port=0;
 context->udpCallbackTable[9].port=0;
 context->udpCallbackTable[10].port=0;
 context->udpCallbackTable[11].port=0;
 context->udpCallbackTable[12].port=0;
 context->udpCallbackTable[13].port=0;
 context->udpCallbackTable[14].port=0;
 context->udpCallbackTable[15].port=0;
 context->udpCallbackTable[16].port=0;
 context->udpCallbackTable[17].port=0;
 context->udpCallbackTable[18].port=0;
 context->udpCallbackTable[19].port=0;
 context->socketTable[0].type=SOCKET_TYPE_DGRAM;context->socketTable[0].localPort=port;
 used=udpIsPortInUse(context,port);
 /*@ assert socket_hit_0: used==TRUE; */
 context->socketTable[0].localPort=53;
 used=udpIsPortInUse(context,54);
 /*@ assert socket_miss_0: used==FALSE; */
 context->socketTable[0].type=SOCKET_TYPE_STREAM;
 context->socketTable[1].type=SOCKET_TYPE_DGRAM;context->socketTable[1].localPort=port;
 used=udpIsPortInUse(context,port);
 /*@ assert socket_hit_1: used==TRUE; */
 context->socketTable[1].localPort=53;
 used=udpIsPortInUse(context,54);
 /*@ assert socket_miss_1: used==FALSE; */
 context->socketTable[1].type=SOCKET_TYPE_STREAM;
 context->socketTable[2].type=SOCKET_TYPE_DGRAM;context->socketTable[2].localPort=port;
 used=udpIsPortInUse(context,port);
 /*@ assert socket_hit_2: used==TRUE; */
 context->socketTable[2].localPort=53;
 used=udpIsPortInUse(context,54);
 /*@ assert socket_miss_2: used==FALSE; */
 context->socketTable[2].type=SOCKET_TYPE_STREAM;
 context->socketTable[3].type=SOCKET_TYPE_DGRAM;context->socketTable[3].localPort=port;
 used=udpIsPortInUse(context,port);
 /*@ assert socket_hit_3: used==TRUE; */
 context->socketTable[3].localPort=53;
 used=udpIsPortInUse(context,54);
 /*@ assert socket_miss_3: used==FALSE; */
 context->socketTable[3].type=SOCKET_TYPE_STREAM;
 context->socketTable[4].type=SOCKET_TYPE_DGRAM;context->socketTable[4].localPort=port;
 used=udpIsPortInUse(context,port);
 /*@ assert socket_hit_4: used==TRUE; */
 context->socketTable[4].localPort=53;
 used=udpIsPortInUse(context,54);
 /*@ assert socket_miss_4: used==FALSE; */
 context->socketTable[4].type=SOCKET_TYPE_STREAM;
 context->socketTable[5].type=SOCKET_TYPE_DGRAM;context->socketTable[5].localPort=port;
 used=udpIsPortInUse(context,port);
 /*@ assert socket_hit_5: used==TRUE; */
 context->socketTable[5].localPort=53;
 used=udpIsPortInUse(context,54);
 /*@ assert socket_miss_5: used==FALSE; */
 context->socketTable[5].type=SOCKET_TYPE_STREAM;
 context->socketTable[6].type=SOCKET_TYPE_DGRAM;context->socketTable[6].localPort=port;
 used=udpIsPortInUse(context,port);
 /*@ assert socket_hit_6: used==TRUE; */
 context->socketTable[6].localPort=53;
 used=udpIsPortInUse(context,54);
 /*@ assert socket_miss_6: used==FALSE; */
 context->socketTable[6].type=SOCKET_TYPE_STREAM;
 context->socketTable[7].type=SOCKET_TYPE_DGRAM;context->socketTable[7].localPort=port;
 used=udpIsPortInUse(context,port);
 /*@ assert socket_hit_7: used==TRUE; */
 context->socketTable[7].localPort=53;
 used=udpIsPortInUse(context,54);
 /*@ assert socket_miss_7: used==FALSE; */
 context->socketTable[7].type=SOCKET_TYPE_STREAM;
 context->socketTable[8].type=SOCKET_TYPE_DGRAM;context->socketTable[8].localPort=port;
 used=udpIsPortInUse(context,port);
 /*@ assert socket_hit_8: used==TRUE; */
 context->socketTable[8].localPort=53;
 used=udpIsPortInUse(context,54);
 /*@ assert socket_miss_8: used==FALSE; */
 context->socketTable[8].type=SOCKET_TYPE_STREAM;
 context->socketTable[9].type=SOCKET_TYPE_DGRAM;context->socketTable[9].localPort=port;
 used=udpIsPortInUse(context,port);
 /*@ assert socket_hit_9: used==TRUE; */
 context->socketTable[9].localPort=53;
 used=udpIsPortInUse(context,54);
 /*@ assert socket_miss_9: used==FALSE; */
 context->socketTable[9].type=SOCKET_TYPE_STREAM;
 context->socketTable[10].type=SOCKET_TYPE_DGRAM;context->socketTable[10].localPort=port;
 used=udpIsPortInUse(context,port);
 /*@ assert socket_hit_10: used==TRUE; */
 context->socketTable[10].localPort=53;
 used=udpIsPortInUse(context,54);
 /*@ assert socket_miss_10: used==FALSE; */
 context->socketTable[10].type=SOCKET_TYPE_STREAM;
 context->socketTable[11].type=SOCKET_TYPE_DGRAM;context->socketTable[11].localPort=port;
 used=udpIsPortInUse(context,port);
 /*@ assert socket_hit_11: used==TRUE; */
 context->socketTable[11].localPort=53;
 used=udpIsPortInUse(context,54);
 /*@ assert socket_miss_11: used==FALSE; */
 context->socketTable[11].type=SOCKET_TYPE_STREAM;
 context->socketTable[12].type=SOCKET_TYPE_DGRAM;context->socketTable[12].localPort=port;
 used=udpIsPortInUse(context,port);
 /*@ assert socket_hit_12: used==TRUE; */
 context->socketTable[12].localPort=53;
 used=udpIsPortInUse(context,54);
 /*@ assert socket_miss_12: used==FALSE; */
 context->socketTable[12].type=SOCKET_TYPE_STREAM;
 context->socketTable[13].type=SOCKET_TYPE_DGRAM;context->socketTable[13].localPort=port;
 used=udpIsPortInUse(context,port);
 /*@ assert socket_hit_13: used==TRUE; */
 context->socketTable[13].localPort=53;
 used=udpIsPortInUse(context,54);
 /*@ assert socket_miss_13: used==FALSE; */
 context->socketTable[13].type=SOCKET_TYPE_STREAM;
 context->socketTable[14].type=SOCKET_TYPE_DGRAM;context->socketTable[14].localPort=port;
 used=udpIsPortInUse(context,port);
 /*@ assert socket_hit_14: used==TRUE; */
 context->socketTable[14].localPort=53;
 used=udpIsPortInUse(context,54);
 /*@ assert socket_miss_14: used==FALSE; */
 context->socketTable[14].type=SOCKET_TYPE_STREAM;
 context->socketTable[15].type=SOCKET_TYPE_DGRAM;context->socketTable[15].localPort=port;
 used=udpIsPortInUse(context,port);
 /*@ assert socket_hit_15: used==TRUE; */
 context->socketTable[15].localPort=53;
 used=udpIsPortInUse(context,54);
 /*@ assert socket_miss_15: used==FALSE; */
 context->socketTable[15].type=SOCKET_TYPE_STREAM;
 context->udpCallbackTable[0].callback=proofUdpCallback;context->udpCallbackTable[0].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_0: used==TRUE; */
 context->udpCallbackTable[0].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_0: used==FALSE; */
 context->udpCallbackTable[0].callback=NULL;
 context->udpCallbackTable[1].callback=proofUdpCallback;context->udpCallbackTable[1].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_1: used==TRUE; */
 context->udpCallbackTable[1].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_1: used==FALSE; */
 context->udpCallbackTable[1].callback=NULL;
 context->udpCallbackTable[2].callback=proofUdpCallback;context->udpCallbackTable[2].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_2: used==TRUE; */
 context->udpCallbackTable[2].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_2: used==FALSE; */
 context->udpCallbackTable[2].callback=NULL;
 context->udpCallbackTable[3].callback=proofUdpCallback;context->udpCallbackTable[3].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_3: used==TRUE; */
 context->udpCallbackTable[3].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_3: used==FALSE; */
 context->udpCallbackTable[3].callback=NULL;
 context->udpCallbackTable[4].callback=proofUdpCallback;context->udpCallbackTable[4].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_4: used==TRUE; */
 context->udpCallbackTable[4].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_4: used==FALSE; */
 context->udpCallbackTable[4].callback=NULL;
 context->udpCallbackTable[5].callback=proofUdpCallback;context->udpCallbackTable[5].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_5: used==TRUE; */
 context->udpCallbackTable[5].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_5: used==FALSE; */
 context->udpCallbackTable[5].callback=NULL;
 context->udpCallbackTable[6].callback=proofUdpCallback;context->udpCallbackTable[6].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_6: used==TRUE; */
 context->udpCallbackTable[6].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_6: used==FALSE; */
 context->udpCallbackTable[6].callback=NULL;
 context->udpCallbackTable[7].callback=proofUdpCallback;context->udpCallbackTable[7].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_7: used==TRUE; */
 context->udpCallbackTable[7].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_7: used==FALSE; */
 context->udpCallbackTable[7].callback=NULL;
 context->udpCallbackTable[8].callback=proofUdpCallback;context->udpCallbackTable[8].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_8: used==TRUE; */
 context->udpCallbackTable[8].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_8: used==FALSE; */
 context->udpCallbackTable[8].callback=NULL;
 context->udpCallbackTable[9].callback=proofUdpCallback;context->udpCallbackTable[9].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_9: used==TRUE; */
 context->udpCallbackTable[9].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_9: used==FALSE; */
 context->udpCallbackTable[9].callback=NULL;
 context->udpCallbackTable[10].callback=proofUdpCallback;context->udpCallbackTable[10].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_10: used==TRUE; */
 context->udpCallbackTable[10].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_10: used==FALSE; */
 context->udpCallbackTable[10].callback=NULL;
 context->udpCallbackTable[11].callback=proofUdpCallback;context->udpCallbackTable[11].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_11: used==TRUE; */
 context->udpCallbackTable[11].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_11: used==FALSE; */
 context->udpCallbackTable[11].callback=NULL;
 context->udpCallbackTable[12].callback=proofUdpCallback;context->udpCallbackTable[12].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_12: used==TRUE; */
 context->udpCallbackTable[12].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_12: used==FALSE; */
 context->udpCallbackTable[12].callback=NULL;
 context->udpCallbackTable[13].callback=proofUdpCallback;context->udpCallbackTable[13].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_13: used==TRUE; */
 context->udpCallbackTable[13].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_13: used==FALSE; */
 context->udpCallbackTable[13].callback=NULL;
 context->udpCallbackTable[14].callback=proofUdpCallback;context->udpCallbackTable[14].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_14: used==TRUE; */
 context->udpCallbackTable[14].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_14: used==FALSE; */
 context->udpCallbackTable[14].callback=NULL;
 context->udpCallbackTable[15].callback=proofUdpCallback;context->udpCallbackTable[15].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_15: used==TRUE; */
 context->udpCallbackTable[15].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_15: used==FALSE; */
 context->udpCallbackTable[15].callback=NULL;
 context->udpCallbackTable[16].callback=proofUdpCallback;context->udpCallbackTable[16].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_16: used==TRUE; */
 context->udpCallbackTable[16].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_16: used==FALSE; */
 context->udpCallbackTable[16].callback=NULL;
 context->udpCallbackTable[17].callback=proofUdpCallback;context->udpCallbackTable[17].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_17: used==TRUE; */
 context->udpCallbackTable[17].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_17: used==FALSE; */
 context->udpCallbackTable[17].callback=NULL;
 context->udpCallbackTable[18].callback=proofUdpCallback;context->udpCallbackTable[18].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_18: used==TRUE; */
 context->udpCallbackTable[18].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_18: used==FALSE; */
 context->udpCallbackTable[18].callback=NULL;
 context->udpCallbackTable[19].callback=proofUdpCallback;context->udpCallbackTable[19].port=port;
 used=udpIsPortInUse(context,port);
 /*@ assert callback_hit_19: used==TRUE; */
 context->udpCallbackTable[19].port=53;
 used=udpIsPortInUse(context,54);
 /*@ assert callback_miss_19: used==FALSE; */
 context->udpCallbackTable[19].callback=NULL;
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
 /*@ assert unrelated_unwritten: !\initialized(&context->numInterfaces); */
}
