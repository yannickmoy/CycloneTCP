#include "web_socket/web_socket.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(WEB_SOCKET_SUPPORT==ENABLED,"WebSocket enabled");
void proofEvaGeneratedEntry(void) {
NetContext context;Socket socket;WebSocket ws;error_t result;
 systime_t timeout=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 result=webSocketSetTimeout(NULL,timeout);
 /*@ assert null_result: result==ERROR_INVALID_PARAMETER; */
 ws.socket=NULL;result=webSocketSetTimeout(&ws,timeout);
 /*@ assert local: result==NO_ERROR && ws.timeout==timeout; */
 /*@ assert unused: !\initialized(&ws.state); */
 socket.netContext=&context;ws.socket=&socket;result=webSocketSetTimeout(&ws,timeout);
 /*@ assert both: result==NO_ERROR && ws.timeout==timeout && socket.timeout==timeout; */
 /*@ assert partial: !\initialized(&socket.type) && !\initialized(&context.mutex); */
 context.socketTable[0].netContext=&context;ws.socket=&context.socketTable[0];result=webSocketSetTimeout(&ws,timeout);
 /*@ assert embedded: result==NO_ERROR && ws.timeout==timeout && context.socketTable[0].timeout==timeout; */
 /*@ assert context_unused: !\initialized(&context.running); */
 result=socketSetTimeout(NULL,timeout);
 /*@ assert helper_null: result==ERROR_INVALID_PARAMETER; */

}
