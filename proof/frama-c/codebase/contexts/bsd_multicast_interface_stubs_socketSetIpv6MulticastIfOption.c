#include "core/bsd_socket_options.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(IPV6_SUPPORT == ENABLED && sizeof(IN_ADDR)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed feature, IN_ADDR layout and signed length");
void proofEvaGeneratedEntry(void) {
 Socket socket;struct in_addr address;
 int_t result=socketSetIpv6MulticastIfOption(NULL,NULL,0);
 /*@ assert null_short_status: result==SOCKET_ERROR; */
 result=socketSetIpv6MulticastIfOption(NULL,NULL,4);
 /*@ assert null_success: result==SOCKET_SUCCESS; */
 result=socketSetIpv6MulticastIfOption(&socket,NULL,0);
 /*@ assert short_status: result==SOCKET_ERROR; */
 /*@ assert short_errno: socket.errnoCode==EFAULT; */
 /*@ assert errno_initialized: \initialized(&socket.errnoCode); */
 /*@ assert unrelated_unwritten: !\initialized(&socket.netContext); */
 result=socketSetIpv6MulticastIfOption(&socket+1,&address+1,INT_MAX);
 /*@ assert one_past_success: result==SOCKET_SUCCESS; */
 /*@ assert address_unwritten: !\initialized(&address.s_addr); */
 int_t savedErrno=Frama_C_interval(INT32_MIN,INT32_MAX);
 socklen_t requested=Frama_C_interval(INT32_MIN,INT32_MAX);
 /*@ assert arbitrary_inputs_initialized: \initialized(&savedErrno) && \initialized(&requested); */
 socket.errnoCode=savedErrno;
 if(requested<4) result=socketSetIpv6MulticastIfOption(&socket,&address,requested);
 else result=socketSetIpv6MulticastIfOption(&socket,&address,requested);
 /*@ assert exact_status: result==(requested<4 ? SOCKET_ERROR : SOCKET_SUCCESS); */
 /*@ assert errno_result: socket.errnoCode==(requested<4 ? EFAULT : savedErrno); */
 /*@ assert errno_still_initialized: \initialized(&socket.errnoCode); */
 /*@ assert input_still_unwritten: !\initialized(&address.s_addr); */
 /*@ assert context_still_unwritten: !\initialized(&socket.netContext); */
 if(requested<4) result=socketSetIpv6MulticastIfOption(NULL,NULL,requested);
 else result=socketSetIpv6MulticastIfOption(NULL,NULL,requested);
 /*@ assert null_exact_status: result==(requested<4 ? SOCKET_ERROR : SOCKET_SUCCESS); */
}
