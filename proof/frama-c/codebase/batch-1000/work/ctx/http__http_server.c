// EVAX: -eva-split-return auto -eva-slevel-function evaDigits:60,httpSendResponse:30
/* Server and connection with any contents and callbacks; any request; socket, TLS, file system and header formatting functions may fail or succeed in any way.
   Reads succeed with at least one byte. The two task functions never return by design. Body length sent at once at most 4 GB (32-bit size_t targets). */
#include <__fc_builtin.h>
#include "core/net.h"
#include "http/http_server.h"
#include "http/http_server_auth.h"
#include "http/http_server_misc.h"
#include "http/mime.h"
#include "http/ssi.h"
#include "str.h"
#include "@WORK@/ctx/cstr.h"
#define NDET Frama_C_interval(0, 1)
#define ANYERR (NDET ? NO_ERROR : Frama_C_interval(1, 600))
#define UNK(x) Frama_C_make_unknown((char *) &x, sizeof(x))
#define TXT(x) { UNK(x); x[sizeof(x) - 1] = 0; }
#include "fs_port.h"
#include "encoding/base64.h"
static HttpServerContext srv; static HttpConnection con[2]; static Socket sock; static char_t hdr[201];
#define PTR (NDET ? NULL : hdr)
static error_t rnd(uint8_t *data, size_t length) { Frama_C_make_unknown((char *) data, length); return ANYERR; }
static HttpAccessStatus authCb(HttpConnection *c, const char_t *user, const char_t *uri) { return Frama_C_interval(0, 3); }
static error_t cb(HttpConnection *c, const char_t *s) { return ANYERR; }
static void any(HttpConnection *c)
{ c->settings = &srv.settings; c->serverContext = &srv; c->socket = &sock; TXT(srv.settings.rootDirectory) TXT(srv.settings.defaultDocument)   srv.settings.cgiCallback = NDET ? NULL : cb; srv.settings.requestCallback = NDET ? NULL : cb; srv.settings.uriNotFoundCallback = NDET ? NULL : cb;
  TXT(c->request.method) TXT(c->request.uri) TXT(c->request.queryString)   TXT(hdr)           
  c->request.keepAlive = NDET; c->request.chunkedEncoding = NDET; UNK(c->request.byteCount); c->request.lastChunk = NDET;      c->response.keepAlive = NDET; c->response.chunkedEncoding = NDET; UNK(c->response.byteCount); UNK(c->buffer); UNK(c->cgiParam); c->status = Frama_C_interval(0, 3); c->running = NDET;  
#if (HTTP_SERVER_BASIC_AUTH_SUPPORT == ENABLED || HTTP_SERVER_DIGEST_AUTH_SUPPORT == ENABLED)
srv.settings.randCallback = NDET ? NULL : rnd;srv.settings.authCallback = NDET ? NULL : authCb;TXT(c->request.auth.user)c->request.auth.found = NDET;c->request.auth.mode = Frama_C_interval(0, 2);c->response.auth.mode = Frama_C_interval(0, 2);
#endif
#if (HTTP_SERVER_BASIC_AUTH_SUPPORT == ENABLED)
c->request.auth.password = PTR;
#endif
#if (HTTP_SERVER_DIGEST_AUTH_SUPPORT == ENABLED)
c->request.auth.realm = PTR;c->request.auth.nonce = PTR;c->request.auth.uri = PTR;c->request.auth.qop = PTR;c->request.auth.nc = PTR;c->request.auth.cnonce = PTR;c->request.auth.response = PTR;c->request.auth.opaque = PTR;c->response.auth.stale = NDET;UNK(srv.nonceCache); { int i; //@ loop unroll 10;
  for(i = 0; i < HTTP_SERVER_NONCE_CACHE_SIZE; i++) srv.nonceCache[i].nonce[sizeof(srv.nonceCache[i].nonce) - 1] = 0; } 
#endif
#if (HTTP_SERVER_WEB_SOCKET_SUPPORT == ENABLED)
TXT(c->request.clientKey)c->request.upgradeWebSocket = NDET;c->request.connectionUpgrade = NDET;
#endif
#if (HTTP_SERVER_GZIP_TYPE_SUPPORT == ENABLED)
c->request.acceptGzipEncoding = NDET;
#endif
}
error_t httpSend(HttpConnection *connection, const void *data, size_t length, uint_t flags) { uint8_t a; if(length > 0) { a = ((const uint8_t *) data)[0]; a = ((const uint8_t *) data)[length - 1]; } return ANYERR; }
static int file; FsFile *fsOpenFile(const char_t *path, uint_t mode) { evaStrlen(path); return NDET ? NULL : (FsFile *) &file; } void fsCloseFile(FsFile *f) { }
error_t fsGetFileSize(const char_t *path, uint32_t *size) { evaStrlen(path); if(NDET) return Frama_C_interval(1, 600); UNK(*size); return NO_ERROR; }
/* A file ends after finitely many reads. */
error_t fsReadFile(FsFile *f, void *data, size_t size, size_t *length) { *length = 0; if(NDET) return Frama_C_interval(1, 600); if(size == 0) return ERROR_END_OF_FILE; Frama_C_make_unknown(data, size); *length = Frama_C_unsigned_long_interval(1, size); return NO_ERROR; }
void httpGetAbsolutePath(HttpConnection *connection, const char_t *relative, char_t *absolute, size_t maxLen) { evaStrlen(relative); Frama_C_make_unknown(absolute, maxLen); absolute[maxLen - 1] = 0; }
bool_t httpCompExtension(const char_t *filename, const char_t *extension) { evaStrlen(filename); return NDET; } const char_t *mimeGetType(const char_t *filename) { evaStrlen(filename); return "text/html"; }
/* base64Decode, from its body: at most 3/4 of the input, in place allowed. */
error_t base64Decode(const char_t *input, size_t inputLen, void *output, size_t *outputLen) { uint8_t a; if(inputLen > 0) a = input[inputLen - 1]; if(NDET) return Frama_C_interval(1, 600); *outputLen = Frama_C_unsigned_long_interval(0, inputLen / 4 * 3); if(*outputLen > 0) Frama_C_make_unknown(output, *outputLen); return NO_ERROR; }
const IpAddr IP_ADDR_ANY = {0}; const OsTaskParameters OS_TASK_DEFAULT_PARAMS = {0}; static NetContext net; static NetInterface nif;
NetContext *netGetDefaultContext(void) { return &net; } bool_t osCreateSemaphore(OsSemaphore *s, uint_t count) { UNK(*s); return NDET; } bool_t osCreateEvent(OsEvent *e) { UNK(*e); return NDET; } bool_t osCreateMutex(OsMutex *m) { UNK(*m); return NDET; }
OsTaskId osCreateTask(const char_t *name, OsTaskCode code, void *arg, const OsTaskParameters *params) { return NDET ? OS_INVALID_TASK_ID : (OsTaskId) 1; } bool_t osWaitForSemaphore(OsSemaphore *s, systime_t t) { return NDET; } void osReleaseSemaphore(OsSemaphore *s) { } void osSetEvent(OsEvent *e) { } bool_t osWaitForEvent(OsEvent *e, systime_t t) { return NDET; }
Socket *socketOpenEx(NetContext *context, uint_t type, uint_t protocol) { return NDET ? NULL : &sock; } error_t socketSetTimeout(Socket *s, systime_t t) { return ANYERR; } error_t socketBindToInterface(Socket *s, NetInterface *i) { return ANYERR; } error_t socketBind(Socket *s, const IpAddr *a, uint16_t p) { size_t l = a->length; return ANYERR; } error_t socketListen(Socket *s, uint_t b) { return ANYERR; }
Socket *socketAccept(Socket *s, IpAddr *a, uint16_t *p) { if(NDET) return NULL; UNK(*a); UNK(*p); return &sock; } error_t socketShutdown(Socket *s, uint_t how) { return ANYERR; } void socketClose(Socket *s) { } char_t *ipAddrToString(const IpAddr *a, char_t *str) { return "0.0.0.0"; }
#include "resource_manager.h"
static uint8_t res[4096]; error_t resGetData(const char_t *path, const uint8_t **data, size_t *length) { evaStrlen(path); if(NDET) return Frama_C_interval(1, 600); UNK(res); *data = res; *length = Frama_C_interval(0, 4096); return NO_ERROR; }
static TlsContext *const TLS = (TlsContext *) &srv; 
#define TLS1(f, ...) error_t f(TlsContext *context, __VA_ARGS__) { return ANYERR; }
TlsContext *tlsInit(void) { return NDET ? NULL : TLS; } TLS1(tlsSetConnectionEnd, TlsConnectionEnd entity) TLS1(tlsSetSocketCallbacks, TlsSocketSendCallback socketSendCallback, TlsSocketReceiveCallback socketReceiveCallback, TlsSocketHandle handle) error_t tlsConnect(TlsContext *context) { return ANYERR; } error_t tlsShutdown(TlsContext *context) { return ANYERR; } void tlsFree(TlsContext *context) { }
static error_t tlsCb(HttpConnection *c, TlsContext *t) { return ANYERR; }
error_t httpReadRequestHeader(HttpConnection *c) { if(NDET) return Frama_C_interval(1, 600); any(c); return NO_ERROR; } void httpInitResponseHeader(HttpConnection *c) { c->response.keepAlive = NDET; c->response.chunkedEncoding = NDET; }
error_t httpFormatResponseHeader(HttpConnection *c, char_t *buffer) { Frama_C_make_unknown(buffer, HTTP_SERVER_BUFFER_SIZE); buffer[HTTP_SERVER_BUFFER_SIZE - 1] = 0; return ANYERR; } error_t httpReadChunkSize(HttpConnection *c) { if(NDET) return Frama_C_interval(1, 600); UNK(c->request.byteCount); c->request.lastChunk = NDET; return NO_ERROR; }
error_t httpReceive(HttpConnection *c, void *data, size_t size, size_t *received, uint_t flags) { if(NDET) return Frama_C_interval(1, 600); Frama_C_make_unknown(data, size); *received = Frama_C_unsigned_long_interval(1, size); return NO_ERROR; }
error_t ssiExecuteScript(HttpConnection *c, const char_t *uri, uint_t level) { return ANYERR; }
static WebSocket ws; WebSocket *webSocketUpgradeSocket(Socket *s) { return NDET ? NULL : &ws; } WebSocket *webSocketUpgradeSecureSocket(Socket *s, TlsContext *t) { return NDET ? NULL : &ws; } error_t webSocketSetClientKey(WebSocket *w, const char_t *key) { evaStrlen(key); return ANYERR; } void webSocketClose(WebSocket *w) { }
static char_t msg[1200];
static void page(int i) { httpSendErrorResponse(con, Frama_C_interval(0, 999), msg + 1199 - i); httpSendRedirectResponse(con, Frama_C_interval(0, 999), msg + 1199 - i); }
void eva_main(void)
{
   HttpServerSettings set; static uint8_t data[300]; size_t n; HttpServerSettings *s = &set; int i;
   httpServerGetDefaultSettings(&set); httpServerInit(NULL, s); httpServerInit(&srv, &set); set.connections = con; set.maxConnections = NDET ? 0 : NDET ? 1 : 2; set.interface = NDET ? NULL : &nif; nif.netContext = &net; set.netContext = NDET ? NULL : &net; httpServerInit(&srv, &set);
   httpServerStart(NULL); srv.settings = set; srv.connections = con; srv.settings.maxConnections = 2; httpServerStart(&srv);
   any(con); httpWriteHeader(con); any(con); httpReadStream(con, data, Frama_C_interval(0, 300), &n, Frama_C_interval(0, 65535)); any(con); httpWriteStream(con, data, Frama_C_interval(0, 300)); any(con); httpCloseStream(con); any(con); httpSendResponse(con, con->request.uri);
   any(con); httpSendErrorResponse(con, Frama_C_interval(0, 999), "The requested page could not be found"); any(con); httpCheckWebSocketHandshake(con); any(con); con->tlsContext = NDET ? NULL : TLS; httpUpgradeToWebSocket(con);
   //@ loop unroll 1300;
   for(i = 0; i < 1199; i++) msg[i] = Frama_C_interval(1, 127);
   //@ loop unroll 1300;
   for(i = 0; i < 1200; i += (i > 870 && i < 920) || (i > 410 && i < 450) || i < 4 ? 1 : 40) page(i);
   any(con); any(con + 1); srv.settings.maxConnections = 2; srv.settings.tlsInitCallback = NDET ? NULL : tlsCb; if(NDET) httpListenerTask(&srv); else httpConnectionTask(con);
}
