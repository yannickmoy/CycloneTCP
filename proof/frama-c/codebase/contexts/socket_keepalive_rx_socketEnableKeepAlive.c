#include "core/socket.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(TCP_SUPPORT==ENABLED && TCP_KEEP_ALIVE_SUPPORT==ENABLED && sizeof(bool_t)==4 && (bool_t)-1<0 && sizeof(systime_t)==4 && sizeof(uint_t)==4,"Reviewed keep-alive profile");
void proofEvaGeneratedEntry(void){
 NetContext context;Socket *socket=&context.socketTable[0];socket->netContext=&context;
 int_t input=Frama_C_interval(INT_MIN,INT_MAX);
 /*@ assert input_initialized: \initialized(&input); */
 error_t result=socketEnableKeepAlive(NULL,input);
 /*@ assert null_status: result==ERROR_INVALID_PARAMETER; */
 result=socketEnableKeepAlive(socket,0);
 /*@ assert disabled_status: result==NO_ERROR; */
 /*@ assert disabled_flag: socket->keepAliveEnabled==FALSE; */
 /*@ assert disabled_unwritten: !\initialized(&socket->keepAliveProbeCount) && !\initialized(&socket->keepAliveTimestamp); */
 uint32_t ticks=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint_t probes=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systime_t timestamp=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 bool_t enabled=Frama_C_interval(INT_MIN,INT_MAX);
 /*@ assert arbitrary_inputs_initialized: \initialized(&ticks) && \initialized(&probes) && \initialized(&timestamp) && \initialized(&enabled); */
 systemTicks=ticks;socket->keepAliveProbeCount=probes;socket->keepAliveTimestamp=timestamp;socket->keepAliveEnabled=enabled;
 if(input<0)result=socketEnableKeepAlive(socket,input);
 else if(input==0)result=socketEnableKeepAlive(socket,input);
 else result=socketEnableKeepAlive(socket,input);
 /*@ assert success_status: result==NO_ERROR; */
 /*@ assert exact_flag: socket->keepAliveEnabled==(input!=0 ? TRUE : FALSE); */
 /*@ assert exact_probes: socket->keepAliveProbeCount==(input!=0 ? 0 : probes); */
 /*@ assert preserved_timestamp: input==0 ==> socket->keepAliveTimestamp==timestamp; */
 /*@ assert fields_initialized: \initialized(&socket->keepAliveEnabled) && \initialized(&socket->keepAliveProbeCount) && \initialized(&socket->keepAliveTimestamp); */
 /*@ assert context_frame: socket->netContext==&context; */
 /*@ assert unrelated_unwritten: !\initialized(&socket->interface); */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
}
