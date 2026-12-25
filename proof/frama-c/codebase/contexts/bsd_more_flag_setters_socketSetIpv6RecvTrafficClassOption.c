#include "core/bsd_socket_options.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(IPV6_SUPPORT == ENABLED && sizeof(uint_t)==4 && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed feature and numeric widths");
#ifndef _OS_PORT_NONE_H
#error Reviewed no-RTOS backend required
#endif
void proofEvaGeneratedEntry(void) {
 NetContext context;Socket socket;int_t value=1;
 socket.netContext=&context;socket.options=0;
 int_t result=socketSetIpv6RecvTrafficClassOption(&socket,&value,0);
 /*@ assert short_status: result==SOCKET_ERROR; */
 /*@ assert short_errno: socket.errnoCode==EFAULT; */
 /*@ assert errno_initialized: \initialized(&socket.errnoCode); */
 /*@ assert short_options_unchanged: socket.options==0; */
 /*@ assert short_input_unchanged: value==1; */
 /*@ assert unrelated_unwritten: !\initialized(&socket.interface); */
 uint32_t flags=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 int_t savedErrno=Frama_C_interval(INT32_MIN,INT32_MAX),input=Frama_C_interval(INT32_MIN,INT32_MAX);
 socklen_t requested=Frama_C_interval(INT32_MIN,INT32_MAX);
 /*@ assert arbitrary_inputs_initialized: \initialized(&flags) && \initialized(&savedErrno) && \initialized(&input) && \initialized(&requested); */
 socket.options=flags;socket.errnoCode=savedErrno;value=input;
 if(requested<4) result=socketSetIpv6RecvTrafficClassOption(&socket,&value,requested);
 else result=socketSetIpv6RecvTrafficClassOption(&socket,&value,requested);
 /*@ assert exact_status: result==(requested<4 ? SOCKET_ERROR : SOCKET_SUCCESS); */
 /*@ assert exact_options: socket.options==(requested<4 ? flags : (input!=0 ? (flags | SOCKET_OPTION_IPV6_RECV_TRAFFIC_CLASS) : (flags & (uint_t)~SOCKET_OPTION_IPV6_RECV_TRAFFIC_CLASS))); */
 /*@ assert errno_result: socket.errnoCode==(requested<4 ? EFAULT : savedErrno); */
 /*@ assert input_unchanged: value==input; */
 /*@ assert context_unchanged: socket.netContext==&context; */
 /*@ assert options_initialized: \initialized(&socket.options); */
 /*@ assert unrelated_still_unwritten: !\initialized(&socket.interface); */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
}
