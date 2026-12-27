#include "tftp/tftp_client_misc.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void) {
TftpClientContext context;TftpAckPacket packet;
 size_t shortLength=Frama_C_interval(0,3);
 tftpClientProcessAckPacket((TftpClientContext*)0,0,(const TftpAckPacket*)0,shortLength);
 /*@ assert untouched_short: !\initialized(&context.state); */
 context.state=Frama_C_unsigned_int_interval(8,4294967295U);
 tftpClientProcessAckPacket(&context,0,(const TftpAckPacket*)0,4);
 /*@ assert inactive: context.state>=8 && !\initialized(&context.block) && !\initialized(&context.outDataLen); */
 context.state=TFTP_CLIENT_STATE_WRQ;packet.block=0x1100;
 context.block=swapInt16(packet.block);uint16_t port=123;
 /*@ assert accepted_four: tftpAckAccepted(&context,port,&packet,(size_t)4); */
 tftpClientProcessAckPacket(&context,port,&packet,4);
 /*@ assert wrq_state: context.state==TFTP_CLIENT_STATE_ACK && context.outDataLen==0 && context.serverTid==port; */
 /*@ assert partial: !\initialized(&context.socket) && !\initialized(&packet.opcode); */
 context.state=TFTP_CLIENT_STATE_DATA;context.block=17;packet.block=0x1100;
 /*@ assert accepted_max: tftpAckAccepted(&context,port,&packet,(size_t)18446744073709551615ULL); */
 tftpClientProcessAckPacket(&context,port,&packet,18446744073709551615ULL);
 /*@ assert data_state: context.state==TFTP_CLIENT_STATE_ACK && context.outDataLen==0; */
 context.state=TFTP_CLIENT_STATE_LAST_DATA;
 /*@ assert accepted_four: tftpAckAccepted(&context,port,&packet,(size_t)4); */
 tftpClientProcessAckPacket(&context,port,&packet,4);
 /*@ assert complete: context.state==TFTP_CLIENT_STATE_COMPLETE && context.outDataLen==0; */
 
}
