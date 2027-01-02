// EVAX: -eva-split-return auto -eva-unroll-recursive-calls 5
/* Any script contents, any tag, any file system behaviour. Recursion is bounded by HTTP_SERVER_SSI_MAX_RECURSION. */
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
static char_t big[HTTP_SERVER_BUFFER_SIZE]; static char_t p1[600]; void *osAllocMem(size_t size) { if(NDET) return NULL; if(size == HTTP_SERVER_BUFFER_SIZE) { UNK(big); return big; } UNK(p1); return p1; } void osFreeMem(void *p) { }
char_t *strDuplicate(const char_t *s) { size_t n = evaStrlen(s); if(NDET) return NULL; TXT(p1) return p1; } char_t *strTrimWhitespace(char_t *s) { size_t n = evaStrlen(s); return s + Frama_C_unsigned_long_interval(0, n); }
error_t httpWriteHeader(HttpConnection *c) { return ANYERR; } error_t httpWriteStream(HttpConnection *c, const void *data, size_t length) { return httpSend(c, data, length, 0); } error_t httpCloseStream(HttpConnection *c) { return ANYERR; } char_t *ipAddrToString(const IpAddr *a, char_t *str) { Frama_C_make_unknown(str, 40); str[39] = 0; return str; }
void eva_main(void)
{
   static char_t tag[300]; size_t n; int i; //@ loop unroll 32;
   for(i = 0; i < 300; i += (i < 16 ? 1 : 71)) { any(con); UNK(tag); ssiProcessEchoCommand(con, tag + 300 - i, i); any(con); ssiProcessExecCommand(con, tag + 300 - i, i); any(con); ssiProcessIncludeCommand(con, tag + 300 - i, i, con->request.uri, HTTP_SERVER_SSI_MAX_RECURSION); any(con); ssiProcessCommand(con, tag + 300 - i, i, con->request.uri, HTTP_SERVER_SSI_MAX_RECURSION); ssiSearchTag(tag + 300 - i, i, "<!--#", 5, &n); ssiSearchTag(tag + 300 - i, i, "-->", 3, &n); }
   any(con); ssiExecuteScript(con, con->request.uri, 0);
}
