/* Every entry state the API allows: connection open or not, TLS in use or not, callback set or not. */
#include <__fc_builtin.h>
#include "http/http_client.h"
#include "http/http_client_transport.h"
static NetContext net; static NetInterface nif; static char buf[64]; Socket proofSocket; TlsContext proofTls;
static error_t tlsCb(HttpClientContext *c, TlsContext *t, void *p) { return Frama_C_interval(0, 300); }
static HttpClientContext *any(void)
{
   static HttpClientContext c; Frama_C_make_unknown((char *) &c, sizeof(c)); c.interface = Frama_C_interval(0, 1) ? &nif : NULL; c.socket = &proofSocket; c.tlsContext = Frama_C_interval(0, 1) ? &proofTls : NULL;
   c.tlsInitCallback = Frama_C_interval(0, 1) ? tlsCb : NULL; c.netContext = &net; c.tlsInitParam = NULL; return &c;
}
void eva_main(void)
{
   HttpClientContext *c; size_t n; IpAddr a; size_t len; Frama_C_make_unknown((char *) &a, sizeof(a)); Frama_C_make_unknown(buf, 64);
   c = any(); httpClientOpenConnection(c); c = any(); httpClientEstablishConnection(c, &a, Frama_C_interval(0, 65535)); c = any(); httpClientShutdownConnection(c);
   //@ loop unroll 70;
   for(len = 0; len <= 64; len++) {   c = any(); httpClientSendData(c, buf + 64 - len, len, Frama_C_interval(0, 1) ? &n : NULL, Frama_C_interval(0, 65535)); c = any(); httpClientReceiveData(c, buf + 64 - len, len, &n, Frama_C_interval(0, 65535)); }
   c = any(); httpClientSaveSession(c); c = any(); c->socket = NULL; httpClientShutdownConnection(c);
   c = any(); httpClientCloseConnection(c); c->socket = NULL; httpClientCloseConnection(c);
}
