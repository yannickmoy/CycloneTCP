#include "tftp/tftp_client_misc.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void) {
TftpClientContext context;
 size_t shortLength=Frama_C_interval(0,3);
 tftpClientProcessErrorPacket((TftpClientContext*)0,0,(const TftpErrorPacket*)0,shortLength);
 /*@ assert untouched_short: !\initialized(&context.state); */
 context.state=Frama_C_unsigned_int_interval(8,4294967295U);
 tftpClientProcessErrorPacket(&context,0,(const TftpErrorPacket*)0,4);
 /*@ assert inactive_accepted: context.state==TFTP_CLIENT_STATE_ERROR && !\initialized(&context.serverTid); */
 context.state=TFTP_CLIENT_STATE_DATA;context.serverTid=123;
 tftpClientProcessErrorPacket(&context,124,(const TftpErrorPacket*)0,18446744073709551615ULL);
 /*@ assert wrong_port: context.state==TFTP_CLIENT_STATE_DATA && context.serverTid==123; */
 context.state=TFTP_CLIENT_STATE_ACK;
 tftpClientProcessErrorPacket(&context,123,(const TftpErrorPacket*)0,5);
 /*@ assert ack_accepted: context.state==TFTP_CLIENT_STATE_ERROR && context.serverTid==123; */
 /*@ assert partial_context: !\initialized(&context.socket) && !\initialized(&context.outDataLen); */
 
}
