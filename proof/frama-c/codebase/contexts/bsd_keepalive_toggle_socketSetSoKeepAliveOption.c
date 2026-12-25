#include "core/bsd_socket_options.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(TCP_SUPPORT==ENABLED && TCP_KEEP_ALIVE_SUPPORT==ENABLED && sizeof(int_t)==4 && sizeof(socklen_t)==4 && (socklen_t)-1<0 && sizeof(bool_t)==4 && (bool_t)-1<0 && sizeof(systime_t)==4 && sizeof(uint_t)==4,"Reviewed keep-alive widths");
void proofEvaGeneratedEntry(void){
 NetContext context;Socket *socket=&context.socketTable[0];int_t value=1;
 int_t result=socketSetSoKeepAliveOption(NULL,NULL,0);
 /*@ assert null_short_status: result==SOCKET_ERROR; */
 result=socketSetSoKeepAliveOption(NULL,&value,4);
 /*@ assert null_fits_status: result==SOCKET_SUCCESS; */
 result=socketSetSoKeepAliveOption(socket,NULL,0);
 /*@ assert short_status: result==SOCKET_ERROR; */
 /*@ assert short_errno: socket->errnoCode==EFAULT; */
 /*@ assert short_unwritten: !\initialized(&socket->keepAliveEnabled) && !\initialized(&socket->keepAliveProbeCount) && !\initialized(&socket->keepAliveTimestamp); */
 socket->netContext=&context;value=0;result=socketSetSoKeepAliveOption(socket,&value,4);
 /*@ assert disabled_status: result==SOCKET_SUCCESS; */
 /*@ assert disabled_flag: socket->keepAliveEnabled==FALSE; */
 /*@ assert disabled_unwritten: !\initialized(&socket->keepAliveProbeCount) && !\initialized(&socket->keepAliveTimestamp); */
 uint32_t ticks=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint_t oldProbes=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systime_t oldTime=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 bool_t oldEnabled=Frama_C_interval(INT_MIN,INT_MAX);
 int_t input=Frama_C_interval(INT_MIN,INT_MAX),savedErrno=Frama_C_interval(INT_MIN,INT_MAX);
 socklen_t length=Frama_C_interval(INT_MIN,INT_MAX);
 /*@ assert arbitrary_inputs_initialized: \initialized(&ticks) && \initialized(&oldProbes) && \initialized(&oldTime) && \initialized(&oldEnabled) && \initialized(&input) && \initialized(&savedErrno) && \initialized(&length); */
 systemTicks=ticks;socket->keepAliveProbeCount=oldProbes;socket->keepAliveTimestamp=oldTime;socket->keepAliveEnabled=oldEnabled;socket->errnoCode=savedErrno;value=input;
 if(length<4)result=socketSetSoKeepAliveOption(socket,&value,length);
 else if(value<0)result=socketSetSoKeepAliveOption(socket,&value,length);
 else if(value==0)result=socketSetSoKeepAliveOption(socket,&value,length);
 else result=socketSetSoKeepAliveOption(socket,&value,length);
 /*@ assert exact_status: result==(length<4 ? SOCKET_ERROR : SOCKET_SUCCESS); */
 /*@ assert exact_enabled: socket->keepAliveEnabled==(length<4 ? oldEnabled : (input!=0 ? TRUE : FALSE)); */
 /*@ assert exact_probe_count: socket->keepAliveProbeCount==(length>=4 && input!=0 ? 0 : oldProbes); */
 /*@ assert preserved_timestamp: length<4 || input==0 ==> socket->keepAliveTimestamp==oldTime; */
 /*@ assert fields_initialized: \initialized(&socket->keepAliveEnabled) && \initialized(&socket->keepAliveProbeCount) && \initialized(&socket->keepAliveTimestamp); */
 /*@ assert exact_errno: socket->errnoCode==(length<4 ? EFAULT : savedErrno); */
 /*@ assert input_unchanged: value==input; */
 /*@ assert context_unchanged: socket->netContext==&context; */
 /*@ assert unrelated_unwritten: !\initialized(&socket->interface); */
 /*@ assert mutex_unwritten: !\initialized(&context.mutex); */
 bool_t aliasInput=Frama_C_interval(INT_MIN,INT_MAX);
 /*@ assert alias_input_initialized: \initialized(&aliasInput); */
 socket->keepAliveEnabled=aliasInput;
 if(socket->keepAliveEnabled<0)result=socketSetSoKeepAliveOption(socket,&socket->keepAliveEnabled,4);
 else if(socket->keepAliveEnabled==0)result=socketSetSoKeepAliveOption(socket,&socket->keepAliveEnabled,4);
 else result=socketSetSoKeepAliveOption(socket,&socket->keepAliveEnabled,4);
 /*@ assert alias_status: result==SOCKET_SUCCESS; */
 /*@ assert alias_normalized: socket->keepAliveEnabled==(aliasInput!=0 ? TRUE : FALSE); */
 error_t nullResult=socketEnableKeepAlive(NULL,input);
 /*@ assert null_helper_status: nullResult==ERROR_INVALID_PARAMETER; */
}
