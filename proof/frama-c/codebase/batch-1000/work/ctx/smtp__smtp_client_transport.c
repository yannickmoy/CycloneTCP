/* Every entry state the API allows: connection open or not, TLS in use or not, callback set or not. */
#include <__fc_builtin.h>
#include "smtp/smtp_client.h"
#include "smtp/smtp_client_transport.h"
static NetContext net; static NetInterface nif; static char buf[64]; Socket proofSocket; TlsContext proofTls;
static error_t tlsCb(SmtpClientContext *c, TlsContext *t) { return Frama_C_interval(0, 300); }
static SmtpClientContext *any(void)
{
   static SmtpClientContext c; Frama_C_make_unknown((char *) &c, sizeof(c)); c.interface = Frama_C_interval(0, 1) ? &nif : NULL; c.socket = &proofSocket; c.tlsContext = Frama_C_interval(0, 1) ? &proofTls : NULL;
   c.tlsInitCallback = Frama_C_interval(0, 1) ? tlsCb : NULL; c.netContext = &net; return &c;
}
void eva_main(void)
{
   SmtpClientContext *c; size_t n; IpAddr a; size_t len; Frama_C_make_unknown((char *) &a, sizeof(a)); Frama_C_make_unknown(buf, 64);
   c = any(); smtpClientOpenConnection(c); c = any(); smtpClientEstablishConnection(c, &a, Frama_C_interval(0, 65535)); c = any(); smtpClientShutdownConnection(c);
   //@ loop unroll 70;
   for(len = 0; len <= 64; len++) {   c = any(); smtpClientSendData(c, buf + 64 - len, len, Frama_C_interval(0, 1) ? &n : NULL, Frama_C_interval(0, 65535)); c = any(); smtpClientReceiveData(c, buf + 64 - len, len, &n, Frama_C_interval(0, 65535)); }
   c = any(); smtpClientSaveSession(c); c = any(); smtpClientOpenSecureConnection(c); c = any(); c->tlsContext = &proofTls; smtpClientEstablishSecureConnection(c); c = any(); c->socket = NULL; smtpClientShutdownConnection(c);
   c = any(); smtpClientCloseConnection(c); c->socket = NULL; smtpClientCloseConnection(c);
}
