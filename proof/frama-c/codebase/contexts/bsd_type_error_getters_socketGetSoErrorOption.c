#include "core/bsd_socket_options.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(BSD_SOCKET_SUPPORT==ENABLED && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0,"Reviewed BSD signed length profile");
void proofEvaGeneratedEntry(void) {
 Socket socket;int_t value;socklen_t length=0;socket.errnoCode=-17;
 int_t result=socketGetSoErrorOption(&socket,&value,&length);
 /*@ assert short_status: result==SOCKET_ERROR; */
 /*@ assert short_errno: socket.errnoCode==EFAULT; */
 /*@ assert errno_initialized: \initialized(&socket.errnoCode); */
 /*@ assert short_length_unchanged: length==0; */
 /*@ assert output_unwritten: !\initialized(&value); */
 /*@ assert unrelated_unwritten: !\initialized(&socket.netContext); */
 int_t oldErrno=Frama_C_interval(INT32_MIN,INT32_MAX);
 int_t oldValue=Frama_C_interval(INT32_MIN,INT32_MAX);
 socklen_t requested=Frama_C_interval(INT32_MIN,INT32_MAX);
 /*@ assert arbitrary_inputs_initialized: \initialized(&oldErrno) && \initialized(&oldValue) && \initialized(&requested); */
 socket.errnoCode=oldErrno;value=oldValue;length=requested;
 if(requested<4) result=socketGetSoErrorOption(&socket,&value,&length);
 else result=socketGetSoErrorOption(&socket,&value,&length);
 /*@ assert exact_status: result==(requested<4 ? SOCKET_ERROR : SOCKET_SUCCESS); */
 /*@ assert value_result: value==(requested<4 ? oldValue : oldErrno); */
 /*@ assert length_result: length==(requested<4 ? requested : 4); */
 /*@ assert errno_result: socket.errnoCode==(requested<4 ? EFAULT : 0); */
 /*@ assert options_still_unwritten: !\initialized(&socket.options); */
 /*@ assert outputs_initialized: \initialized(&value) && \initialized(&length); */
 /*@ assert context_still_unwritten: !\initialized(&socket.netContext); */
}
