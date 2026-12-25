#include "core/bsd_socket_options.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(BSD_SOCKET_SUPPORT==ENABLED && sizeof(struct timeval)==8 && sizeof(systime_t)==4 && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed BSD timeval layout and numeric widths");
void proofEvaGeneratedEntry(void) {
 Socket socket;struct timeval value;socklen_t length=0;socket.timeout=INFINITE_DELAY;
 int_t result=socketGetSoSndTimeoOption(&socket,&value,&length);
 /*@ assert short_status: result==SOCKET_ERROR; */
 /*@ assert short_errno: socket.errnoCode==EFAULT; */
 /*@ assert errno_initialized: \initialized(&socket.errnoCode); */
 /*@ assert short_length_unchanged: length==0; */
 /*@ assert output_unwritten: !\initialized(&value.tv_sec) && !\initialized(&value.tv_usec); */
 /*@ assert unrelated_unwritten: !\initialized(&socket.netContext); */
 uint32_t input=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 int_t savedErrno=Frama_C_interval(INT32_MIN,INT32_MAX);
 int32_t oldSecs=Frama_C_interval(INT32_MIN,INT32_MAX),oldUsecs=Frama_C_interval(INT32_MIN,INT32_MAX);
 socklen_t requested=Frama_C_interval(INT32_MIN,INT32_MAX);
 /*@ assert arbitrary_inputs_initialized: \initialized(&input) && \initialized(&savedErrno) && \initialized(&oldSecs) && \initialized(&oldUsecs) && \initialized(&requested); */
 socket.timeout=input;socket.errnoCode=savedErrno;value.tv_sec=oldSecs;value.tv_usec=oldUsecs;length=requested;
 if(requested<8) result=socketGetSoSndTimeoOption(&socket,&value,&length);
 else result=socketGetSoSndTimeoOption(&socket,&value,&length);
 /*@ assert exact_status: result==(requested<8 ? SOCKET_ERROR : SOCKET_SUCCESS); */
 /*@ assert seconds_result: value.tv_sec==(requested<8 ? oldSecs : (input==INFINITE_DELAY ? 0 : (int32_t)(input/1000))); */
 /*@ assert microseconds_result: value.tv_usec==(requested<8 ? oldUsecs : (input==INFINITE_DELAY ? 0 : (int32_t)((input%1000)*1000))); */
 /*@ assert length_result: length==(requested<8 ? requested : 8); */
 /*@ assert errno_result: socket.errnoCode==(requested<8 ? EFAULT : savedErrno); */
 /*@ assert timeout_unchanged: socket.timeout==input; */
 /*@ assert outputs_initialized: \initialized(&value.tv_sec) && \initialized(&value.tv_usec) && \initialized(&length); */
 /*@ assert context_still_unwritten: !\initialized(&socket.netContext); */
}
