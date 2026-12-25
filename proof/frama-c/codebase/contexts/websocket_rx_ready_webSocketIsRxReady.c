#include "web_socket/web_socket.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if WEB_SOCKET_TLS_SUPPORT != ENABLED || DTLS_SUPPORT != DISABLED
#error This replay covers TLS enabled, DTLS disabled
#endif
void proofEvaGeneratedEntry(void) {
 WebSocket ws; TlsContext tls;
 ws.tlsContext=NULL;
 bool_t result=webSocketIsRxReady(&ws);
 /*@ assert plain_false: result==FALSE; */
 /*@ assert plain_unrelated: !\initialized(&ws.timeout); */
 ws.tlsContext=&tls;tls.rxBufferLen=0;
 result=webSocketIsRxReady(&ws);
 /*@ assert empty_false: result==FALSE; */
 /*@ assert empty_preserved: tls.rxBufferLen==0; */
 /*@ assert unused_transport: !\initialized(&tls.transportProtocol); */
 /*@ assert unused_buffer: !\initialized(&tls.rxBuffer); */
 size_t count=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 tls.rxBufferLen=count;result=webSocketIsRxReady(&ws);
 /*@ assert exact: result==(count>0 ? TRUE:FALSE); */
 /*@ assert count_preserved: tls.rxBufferLen==count; */
 /*@ assert pointer_preserved: ws.tlsContext==&tls; */
 /*@ assert still_unrelated: !\initialized(&ws.timeout); */
 static const TlsContext readonlyTls={.rxBufferLen=SIZE_MAX};
 static const WebSocket readonlyWs={.tlsContext=(TlsContext *)&readonlyTls};
 result=webSocketIsRxReady((WebSocket *)&readonlyWs);
 /*@ assert readonly_true: result==TRUE; */
 result=tlsIsRxReady(NULL);
 /*@ assert null_helper: result==FALSE; */
}
