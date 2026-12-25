#include "core/bsd_socket_options.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(TCP_SUPPORT==ENABLED && TCP_KEEP_ALIVE_SUPPORT==ENABLED && sizeof(uint_t)==4 && sizeof(systime_t)==4 && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed feature and numeric widths");
#ifndef _OS_PORT_NONE_H
#error Reviewed no-RTOS profile required
#endif
void proofEvaGeneratedEntry(void) {
 Socket socket;int_t value=1;
 int_t result=socketSetTcpKeepIntvlOption(&socket,&value,0);
 /*@ assert short_status: result==SOCKET_ERROR; */
 /*@ assert short_errno: socket.errnoCode==EFAULT; */
 /*@ assert errno_initialized: \initialized(&socket.errnoCode); */
 /*@ assert field_unwritten: !\initialized(&socket.keepAliveInterval); */
 /*@ assert short_input_unchanged: value==1; */
 /*@ assert unrelated_unwritten: !\initialized(&socket.interface); */
 value=-1;result=socketSetTcpKeepIntvlOption(&socket,&value,4);
 /*@ assert invalid_status: result==SOCKET_ERROR; */
 /*@ assert invalid_errno: socket.errnoCode==EINVAL; */
 /*@ assert invalid_field_unwritten: !\initialized(&socket.keepAliveInterval); */
 uint32_t oldField=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 int_t savedErrno=Frama_C_interval(INT32_MIN,INT32_MAX),input=Frama_C_interval(INT32_MIN,INT32_MAX);
 socklen_t requested=Frama_C_interval(INT32_MIN,INT32_MAX);
 /*@ assert arbitrary_inputs_initialized: \initialized(&oldField) && \initialized(&savedErrno) && \initialized(&input) && \initialized(&requested); */
 socket.keepAliveInterval=oldField;socket.errnoCode=savedErrno;value=input;
 if(requested<4) result=socketSetTcpKeepIntvlOption(&socket,&value,requested);
 else if(input<0 || input>INT32_MAX/1000) result=socketSetTcpKeepIntvlOption(&socket,&value,requested);
 else result=socketSetTcpKeepIntvlOption(&socket,&value,requested);
 /*@ assert exact_status: result==(requested<4 || input<0 || input>INT32_MAX/1000 ? SOCKET_ERROR : SOCKET_SUCCESS); */
 /*@ assert exact_field: socket.keepAliveInterval==(requested<4 || input<0 || input>INT32_MAX/1000 ? oldField : input*1000); */
 /*@ assert errno_result: socket.errnoCode==(requested<4 ? EFAULT : (input<0 || input>INT32_MAX/1000) ? EINVAL : savedErrno); */
 /*@ assert input_unchanged: value==input; */
 /*@ assert field_initialized: \initialized(&socket.keepAliveInterval); */
 /*@ assert unrelated_still_unwritten: !\initialized(&socket.interface); */
 /*@ assert context_unwritten: !\initialized(&socket.netContext); */
}
