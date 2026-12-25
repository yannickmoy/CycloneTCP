#include "core/bsd_socket_options.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(IPV6_SUPPORT==ENABLED && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed signed option length and IPv6 profile");
void proofEvaGeneratedEntry(void) {
 Socket socket;int_t value;socklen_t length=0;
 socket.options=SOCKET_OPTION_IPV6_RECV_TRAFFIC_CLASS;
 int_t result=socketGetIpv6RecvTrafficClassOption(&socket,&value,&length);
 /*@ assert short_status: result==SOCKET_ERROR; */
 /*@ assert short_errno: socket.errnoCode==EFAULT; */
 /*@ assert errno_initialized: \initialized(&socket.errnoCode); */
 /*@ assert short_length_unchanged: length==0; */
 /*@ assert output_unwritten: !\initialized(&value); */
 /*@ assert unrelated_unwritten: !\initialized(&socket.netContext); */
 uint32_t flags=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 int_t savedErrno=Frama_C_interval(INT32_MIN,INT32_MAX);
 int_t oldValue=Frama_C_interval(INT32_MIN,INT32_MAX);
 socklen_t requested=Frama_C_interval(INT32_MIN,INT32_MAX);
 /*@ assert arbitrary_inputs_initialized: \initialized(&flags) && \initialized(&savedErrno) && \initialized(&oldValue) && \initialized(&requested); */
 socket.options=flags;socket.errnoCode=savedErrno;value=oldValue;length=requested;
 if(requested<4) result=socketGetIpv6RecvTrafficClassOption(&socket,&value,&length);
 else result=socketGetIpv6RecvTrafficClassOption(&socket,&value,&length);
 /*@ assert exact_status: result==(requested<4 ? SOCKET_ERROR : SOCKET_SUCCESS); */
 /*@ assert value_result: value==(requested<4 ? oldValue : ((flags&SOCKET_OPTION_IPV6_RECV_TRAFFIC_CLASS)!=0 ? TRUE : FALSE)); */
 /*@ assert length_result: length==(requested<4 ? requested : 4); */
 /*@ assert errno_result: socket.errnoCode==(requested<4 ? EFAULT : savedErrno); */
 /*@ assert options_unchanged: socket.options==flags; */
 /*@ assert outputs_initialized: \initialized(&value) && \initialized(&length); */
 /*@ assert context_still_unwritten: !\initialized(&socket.netContext); */
}
