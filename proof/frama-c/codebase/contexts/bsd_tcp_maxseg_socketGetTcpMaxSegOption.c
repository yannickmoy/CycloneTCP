#include "core/bsd_socket_options.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(TCP_SUPPORT==ENABLED && sizeof(TcpState)==4 && (TcpState)-1>0 && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed TCP enum and signed length widths");
#ifndef _OS_PORT_NONE_H
#error Reviewed no-RTOS backend required
#endif
void proofEvaGeneratedEntry(void) {
 NetContext context;Socket socket;int_t value;socklen_t length=0;
 socket.netContext=&context;socket.state=TCP_STATE_CLOSED;socket.mss=1;socket.smss=2;
 int_t result=socketGetTcpMaxSegOption(&socket,&value,&length);
 /*@ assert short_status: result==SOCKET_ERROR; */
 /*@ assert short_errno: socket.errnoCode==EFAULT; */
 /*@ assert errno_initialized: \initialized(&socket.errnoCode); */
 /*@ assert short_length_unchanged: length==0; */
 /*@ assert output_unwritten: !\initialized(&value); */
 /*@ assert unrelated_unwritten: !\initialized(&socket.interface); */
 uint32_t state=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint16_t mss=(uint16_t)Frama_C_interval(0,UINT16_MAX),smss=(uint16_t)Frama_C_interval(0,UINT16_MAX);
 int_t savedErrno=Frama_C_interval(INT32_MIN,INT32_MAX),oldValue=Frama_C_interval(INT32_MIN,INT32_MAX);
 socklen_t requested=Frama_C_interval(INT32_MIN,INT32_MAX);
 /*@ assert arbitrary_inputs_initialized: \initialized(&state) && \initialized(&mss) && \initialized(&smss) && \initialized(&savedErrno) && \initialized(&oldValue) && \initialized(&requested); */
 socket.state=(TcpState)state;socket.mss=mss;socket.smss=smss;socket.errnoCode=savedErrno;value=oldValue;length=requested;
 if(requested<4) result=socketGetTcpMaxSegOption(&socket,&value,&length);
 else result=socketGetTcpMaxSegOption(&socket,&value,&length);
 /*@ assert exact_status: result==(requested<4 ? SOCKET_ERROR : SOCKET_SUCCESS); */
 /*@ assert exact_value: value==(requested<4 ? oldValue : ((state==TCP_STATE_CLOSED || state==TCP_STATE_LISTEN) ? mss : smss)); */
 /*@ assert length_unchanged: length==requested; */
 /*@ assert errno_result: socket.errnoCode==(requested<4 ? EFAULT : savedErrno); */
 /*@ assert socket_fields_unchanged: socket.state==state && socket.mss==mss && socket.smss==smss && socket.netContext==&context; */
 /*@ assert output_initialized: \initialized(&value) && \initialized(&length); */
 /*@ assert unrelated_still_unwritten: !\initialized(&socket.interface); */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
}
