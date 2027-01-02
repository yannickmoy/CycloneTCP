/* Every entry state the API allows: connection open or not, TLS in use or not, callback set or not. */
#include <__fc_builtin.h>
#include "web_socket/web_socket.h"
#include "web_socket/web_socket_transport.h"
static NetContext net; static NetInterface nif; static char buf[64]; Socket proofSocket; TlsContext proofTls;
static error_t tlsCb(WebSocket *c, TlsContext *t) { return Frama_C_interval(0, 300); }
static WebSocket *any(void)
{
   static WebSocket c; Frama_C_make_unknown((char *) &c, sizeof(c)); c.interface = Frama_C_interval(0, 1) ? &nif : NULL; c.socket = &proofSocket; c.tlsContext = Frama_C_interval(0, 1) ? &proofTls : NULL;
   c.tlsInitCallback = Frama_C_interval(0, 1) ? tlsCb : NULL; c.endpoint = Frama_C_interval(0, 1) ? WS_ENDPOINT_CLIENT : WS_ENDPOINT_SERVER; return &c;
}
void eva_main(void)
{
   WebSocket *c; size_t n; IpAddr a; size_t len; Frama_C_make_unknown((char *) &a, sizeof(a)); Frama_C_make_unknown(buf, 64);
   c = any(); webSocketOpenConnection(c); c = any(); if(c->tlsInitCallback != NULL) c->tlsContext = &proofTls; webSocketEstablishConnection(c, &a, Frama_C_interval(0, 65535)); c = any(); webSocketShutdownConnection(c);
   //@ loop unroll 70;
   for(len = 0; len <= 64; len++) {   c = any(); webSocketSendData(c, buf + 64 - len, len, Frama_C_interval(0, 1) ? &n : NULL, Frama_C_interval(0, 65535)); c = any(); webSocketReceiveData(c, buf + 64 - len, len, &n, Frama_C_interval(0, 65535)); }
   c = any(); c->socket = NULL; webSocketOpenConnection(c);
   c = any(); webSocketCloseConnection(c); c->socket = NULL; webSocketCloseConnection(c);
}
