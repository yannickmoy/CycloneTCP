#include "web_socket/web_socket.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed timeout domain");
extern error_t proofCallbackA(WebSocket *,TlsContext *);
extern error_t proofCallbackB(WebSocket *,TlsContext *);
void proofEvaGeneratedEntry(void) {
 WebSocket obj;
 systime_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);obj.timeout=marker;
 WebSocketTlsInitCallback callback=Frama_C_interval(0,1)?proofCallbackA:proofCallbackB;
 error_t e=webSocketRegisterTlsInitCallback(NULL,NULL);
 /*@ assert both_null: e==ERROR_INVALID_PARAMETER; */
 e=webSocketRegisterTlsInitCallback(NULL,callback);
 /*@ assert null_object: e==ERROR_INVALID_PARAMETER; */
 e=webSocketRegisterTlsInitCallback(&obj,NULL);
 /*@ assert null_callback: e==ERROR_INVALID_PARAMETER; */
 /*@ assert destination_unwritten: !\initialized(&obj.tlsInitCallback); */
 e=webSocketRegisterTlsInitCallback(&obj+1,NULL);
 /*@ assert one_past_null_callback: e==ERROR_INVALID_PARAMETER; */
 e=webSocketRegisterTlsInitCallback(&obj,callback);
 /*@ assert exact_store: e==NO_ERROR && obj.tlsInitCallback==callback; */
 /*@ assert destination_initialized: \initialized(&obj.tlsInitCallback); */
 e=webSocketRegisterTlsInitCallback(&obj,proofCallbackB);
 /*@ assert replacement: e==NO_ERROR && obj.tlsInitCallback==proofCallbackB; */
 e=webSocketRegisterTlsInitCallback(&obj,NULL);
 /*@ assert rejected_preserves: e==ERROR_INVALID_PARAMETER && obj.tlsInitCallback==proofCallbackB; */
 /*@ assert timeout_preserved: obj.timeout==marker; */
 /*@ assert socket_unwritten: !\initialized(&obj.socket); */
}
