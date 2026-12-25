#include "core/bsd_socket_options.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(TCP_SUPPORT==ENABLED && SOCKET_MAX_COUNT>0 && sizeof(bool_t)==4 && (bool_t)-1<0 && sizeof(uint_t)==4 && sizeof(size_t)==8 && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed feature, storage and numeric widths");
#ifndef _OS_PORT_NONE_H
#error Reviewed no-RTOS backend required
#endif
void proofEvaGeneratedEntry(void) {
 NetContext context;Socket *socket=&context.socketTable[0];int_t value=1;socket->netContext=&context;
 int_t result=socketSetTcpMaxSegOption(socket,&value,0);
 /*@ assert short_status: result==SOCKET_ERROR; */
 /*@ assert short_errno: socket->errnoCode==EFAULT; */
 /*@ assert errno_initialized: \initialized(&socket->errnoCode); */
 /*@ assert short_field: !\initialized(&socket->mss); */
 /*@ assert short_input_unchanged: value==1; */
 /*@ assert unrelated_unwritten: !\initialized(&socket->interface); */
 uint16_t oldField=(uint16_t)Frama_C_interval(0,UINT16_MAX);
 int_t savedErrno=Frama_C_interval(INT32_MIN,INT32_MAX),input=Frama_C_interval(INT32_MIN,INT32_MAX);
 socklen_t requested=Frama_C_interval(INT32_MIN,INT32_MAX);
 /*@ assert arbitrary_inputs_initialized: \initialized(&oldField) && \initialized(&savedErrno) && \initialized(&input) && \initialized(&requested); */
 socket->mss=oldField;socket->errnoCode=savedErrno;value=input;
 if(requested<4) result=socketSetTcpMaxSegOption(socket,&value,requested);
 else result=socketSetTcpMaxSegOption(socket,&value,requested);
 /*@ assert exact_status: result==(requested<4 ? SOCKET_ERROR : SOCKET_SUCCESS); */
 /*@ assert exact_field: socket->mss==(requested<4 ? oldField : (uint16_t)((size_t)input<TCP_MIN_MSS ? TCP_MIN_MSS : ((size_t)input>TCP_MAX_MSS ? TCP_MAX_MSS : (size_t)input))); */
 /*@ assert errno_result: socket->errnoCode==(requested<4 ? EFAULT : savedErrno); */
 /*@ assert input_unchanged: value==input; */
 /*@ assert context_unchanged: socket->netContext==&context; */
 /*@ assert field_initialized: \initialized(&socket->mss); */
 /*@ assert unrelated_still_unwritten: !\initialized(&socket->interface); */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 size_t ignoredMss=(size_t)Frama_C_unsigned_long_long_interval(0,ULLONG_MAX);
 /*@ assert null_helper_argument_initialized: \initialized(&ignoredMss); */
 error_t nullResult=socketSetMaxSegmentSize(NULL,ignoredMss);
 /*@ assert null_helper_status: nullResult==ERROR_INVALID_PARAMETER; */
}
