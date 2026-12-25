#include "core/bsd_socket_options.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(BSD_SOCKET_SUPPORT==ENABLED && sizeof(struct timeval)==8 && sizeof(systime_t)==4 && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed timeval and numeric widths");
#ifndef _OS_PORT_NONE_H
#error Reviewed no-RTOS backend required
#endif
void proofEvaGeneratedEntry(void) {
 NetContext context;Socket socket;struct timeval value={0,0};socket.netContext=&context;
 int_t result=socketSetSoSndTimeoOption(&socket,&value,0);
 /*@ assert short_status: result==SOCKET_ERROR; */
 /*@ assert short_errno: socket.errnoCode==EFAULT; */
 /*@ assert errno_initialized: \initialized(&socket.errnoCode); */
 /*@ assert timeout_unwritten: !\initialized(&socket.timeout); */
 value.tv_sec=-1;result=socketSetSoSndTimeoOption(&socket,&value,8);
 /*@ assert invalid_status: result==SOCKET_ERROR; */
 /*@ assert invalid_errno: socket.errnoCode==EINVAL; */
 /*@ assert invalid_timeout_unwritten: !\initialized(&socket.timeout); */
 value.tv_sec=0;result=socketSetSoSndTimeoOption(&socket,&value,8);
 /*@ assert zero_status: result==SOCKET_SUCCESS; */
 /*@ assert zero_infinite: socket.timeout==INFINITE_DELAY; */
 /*@ assert timeout_initialized: \initialized(&socket.timeout); */
 value.tv_usec=1;result=socketSetSoSndTimeoOption(&socket,&value,8);
 /*@ assert submillisecond_status: result==SOCKET_SUCCESS; */
 /*@ assert submillisecond_zero: socket.timeout==0; */
 uint32_t oldTimeout=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 int_t savedErrno=Frama_C_interval(INT32_MIN,INT32_MAX),seconds=Frama_C_interval(INT32_MIN,INT32_MAX),microseconds=Frama_C_interval(INT32_MIN,INT32_MAX);
 socklen_t requested=Frama_C_interval(INT32_MIN,INT32_MAX);
 /*@ assert arbitrary_inputs_initialized: \initialized(&oldTimeout) && \initialized(&savedErrno) && \initialized(&seconds) && \initialized(&microseconds) && \initialized(&requested); */
 socket.timeout=oldTimeout;socket.errnoCode=savedErrno;value.tv_sec=seconds;value.tv_usec=microseconds;
 if(requested<8) result=socketSetSoSndTimeoOption(&socket,&value,requested);
 else if(value.tv_sec<0) result=socketSetSoSndTimeoOption(&socket,&value,requested);
 else if(value.tv_usec<0) result=socketSetSoSndTimeoOption(&socket,&value,requested);
 else if(value.tv_usec>=1000000) result=socketSetSoSndTimeoOption(&socket,&value,requested);
 else if(value.tv_sec>INT32_MAX/1000) result=socketSetSoSndTimeoOption(&socket,&value,requested);
 else if(value.tv_sec==INT32_MAX/1000) {
  if(value.tv_usec>=(INT32_MAX%1000+1)*1000) result=socketSetSoSndTimeoOption(&socket,&value,requested);
  else result=socketSetSoSndTimeoOption(&socket,&value,requested);
 } else result=socketSetSoSndTimeoOption(&socket,&value,requested);
 /*@ assert exact_status: result==(requested<8 || (seconds<0 || microseconds<0 || microseconds>=1000000 || seconds>(INT32_MAX-microseconds/1000)/1000) ? SOCKET_ERROR : SOCKET_SUCCESS); */
 /*@ assert exact_timeout: socket.timeout==(requested<8 || (seconds<0 || microseconds<0 || microseconds>=1000000 || seconds>(INT32_MAX-microseconds/1000)/1000) ? oldTimeout : ((seconds==0 && microseconds==0) ? INFINITE_DELAY : seconds*1000+microseconds/1000)); */
 /*@ assert errno_result: socket.errnoCode==(requested<8 ? EFAULT : ((seconds<0 || microseconds<0 || microseconds>=1000000 || seconds>(INT32_MAX-microseconds/1000)/1000) ? EINVAL : savedErrno)); */
 /*@ assert input_unchanged: value.tv_sec==seconds && value.tv_usec==microseconds; */
 /*@ assert context_unchanged: socket.netContext==&context; */
 /*@ assert outputs_initialized: \initialized(&socket.timeout) && \initialized(&socket.errnoCode); */
 /*@ assert unrelated_unwritten: !\initialized(&socket.interface); */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 uint32_t ignoredTimeout=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 /*@ assert null_helper_argument_initialized: \initialized(&ignoredTimeout); */
 error_t nullResult=socketSetTimeout(NULL,ignoredTimeout);
 /*@ assert null_helper_status: nullResult==ERROR_INVALID_PARAMETER; */
}
