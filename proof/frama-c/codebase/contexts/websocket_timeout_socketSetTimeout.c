#include "core/socket.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 NetContext context;Socket socket;error_t result;
 systime_t timeout=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 result=socketSetTimeout(NULL,timeout);
 /*@ assert null_result: result==ERROR_INVALID_PARAMETER; */
 socket.netContext=&context;result=socketSetTimeout(&socket,timeout);
 /*@ assert standalone: result==NO_ERROR && socket.timeout==timeout; */
 /*@ assert partial: !\initialized(&socket.type) && !\initialized(&context.mutex); */
 context.socketTable[0].netContext=&context;result=socketSetTimeout(&context.socketTable[0],timeout);
 /*@ assert embedded: result==NO_ERROR && context.socketTable[0].timeout==timeout; */
 /*@ assert untouched: !\initialized(&context.running); */
}
