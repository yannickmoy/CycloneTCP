#include "core/bsd_socket_options.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(IPV6_SUPPORT == ENABLED && sizeof(uint_t)==4 && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed feature and numeric widths");
#ifndef _OS_PORT_NONE_H
#error Reviewed no-RTOS backend required
#endif
void proofEvaGeneratedEntry(void) {
 Socket socket;int_t value=1;
 int_t result=socketSetIpv6MulticastHopsOption(&socket,&value,0);
 /*@ assert short_status: result==SOCKET_ERROR; */
 /*@ assert short_errno: socket.errnoCode==EFAULT; */
 /*@ assert errno_initialized: \initialized(&socket.errnoCode); */
 /*@ assert field_unwritten: !\initialized(&socket.multicastTtl); */
 /*@ assert short_input_unchanged: value==1; */
 /*@ assert unrelated_unwritten: !\initialized(&socket.interface); */
 uint8_t oldField=(uint8_t)Frama_C_interval(0,UINT8_MAX);
 int_t savedErrno=Frama_C_interval(INT32_MIN,INT32_MAX),input=Frama_C_interval(INT32_MIN,INT32_MAX);
 socklen_t requested=Frama_C_interval(INT32_MIN,INT32_MAX);
 /*@ assert arbitrary_inputs_initialized: \initialized(&oldField) && \initialized(&savedErrno) && \initialized(&input) && \initialized(&requested); */
 socket.multicastTtl=oldField;socket.errnoCode=savedErrno;value=input;
 if(requested<4) result=socketSetIpv6MulticastHopsOption(&socket,&value,requested);
 else result=socketSetIpv6MulticastHopsOption(&socket,&value,requested);
 /*@ assert exact_status: result==(requested<4 ? SOCKET_ERROR : SOCKET_SUCCESS); */
 /*@ assert exact_field: socket.multicastTtl==(requested<4 ? oldField : (uint8_t)input); */
 /*@ assert errno_result: socket.errnoCode==(requested<4 ? EFAULT : savedErrno); */
 /*@ assert input_unchanged: value==input; */
 /*@ assert field_initialized: \initialized(&socket.multicastTtl); */
 /*@ assert unrelated_still_unwritten: !\initialized(&socket.interface); */
 /*@ assert context_unwritten: !\initialized(&socket.netContext); */
}
