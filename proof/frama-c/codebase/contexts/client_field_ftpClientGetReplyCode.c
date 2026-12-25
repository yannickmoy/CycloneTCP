#include "ftp/ftp_client.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed unsigned scalar layout");
void proofEvaGeneratedEntry(void) {
 FtpClientContext context;
 systime_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.timestamp=marker;
 uint_t value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.replyCode=value;
 uint_t result=ftpClientGetReplyCode(NULL);
 /*@ assert null_returns_zero: result==0; */
 result=ftpClientGetReplyCode(&context);
 /*@ assert exact_status: result==value; */
 /*@ assert status_preserved: context.replyCode==value; */
 context.replyCode=0U;result=ftpClientGetReplyCode(&context);
 /*@ assert status_0: result==0; */
 context.replyCode=200U;result=ftpClientGetReplyCode(&context);
 /*@ assert status_200: result==200; */
 context.replyCode=220U;result=ftpClientGetReplyCode(&context);
 /*@ assert status_220: result==220; */
 context.replyCode=999U;result=ftpClientGetReplyCode(&context);
 /*@ assert status_999: result==999; */
 context.replyCode=4294967295U;result=ftpClientGetReplyCode(&context);
 /*@ assert status_4294967295: result==4294967295; */
 /*@ assert timeout_unwritten: !\initialized(&context.timeout); */
 /*@ assert timestamp_preserved: context.timestamp==marker; */
 /*@ assert buffer_unwritten: !\initialized(&context.buffer[0]); */
 /*@ assert network_pointer_unwritten: !\initialized(&context.netContext); */
}
