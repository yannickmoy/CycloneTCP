// EVAX: -eva-split-return auto -eva-slevel-function httpGenerateNonce:100,httpAddAuthenticateField:60,osAcquireMutex:1,httpParseAuthorizationField:60,base64Decode:10
/* Any request header line (up to 200 characters), any state of the nonce cache. */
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
#include "encoding/base64.h"
#include "hash/md5.h"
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
/* base64Decode, from its body: at most 3/4 of the input, in place allowed. */
error_t base64Decode(const char_t *input, size_t inputLen, void *output, size_t *outputLen) { uint8_t a; if(inputLen > 0) a = input[inputLen - 1]; if(NDET) return Frama_C_interval(1, 600); *outputLen = Frama_C_unsigned_long_interval(0, inputLen / 4 * 3); if(*outputLen > 0) Frama_C_make_unknown(output, *outputLen); return NO_ERROR; }
void httpConvertArrayToHexString(const uint8_t *input, size_t inputLen, char_t *output) { uint8_t a = input[inputLen - 1]; //@ loop unroll 40;
   for(size_t i = 0; i < 2 * inputLen; i++) output[i] = Frama_C_interval(48, 102); output[2 * inputLen] = 0; }
static Md5Context md5; void *osAllocMem(size_t size) { return NDET ? NULL : &md5; } void osFreeMem(void *p) { } void md5Init(Md5Context *c) { UNK(*c); } void md5Update(Md5Context *c, const void *data, size_t length) { uint8_t a; if(length > 0) { a = ((const uint8_t *) data)[0]; a = ((const uint8_t *) data)[length - 1]; } } void md5Final(Md5Context *c, uint8_t *digest) { Frama_C_make_unknown((char *) digest, 16); }
void osAcquireMutex(OsMutex *m) { } void osReleaseMutex(OsMutex *m) { } systime_t osGetSystemTime(void) { return Frama_C_unsigned_int_interval(0, 0xFFFFFFFF); } unsigned long strtoul(const char *s, char **e, int b) { evaStrlen(s); if(e) *e = (char *) s; return Frama_C_unsigned_long_interval(0, 0xFFFFFFFFFFFFFFFF); }
error_t strSafeCopy(char_t *dest, const char_t *src, size_t destSize) { size_t n = evaStrlen(src), i; if(n > destSize - 1) n = destSize - 1; Frama_C_make_unknown(dest, destSize); dest[destSize - 1] = 0; return NO_ERROR; }
char_t *strTrimWhitespace(char_t *s) { size_t n = evaStrlen(s); size_t a = Frama_C_unsigned_long_interval(0, n); return s + a; }
void eva_main(void)
{
   static char_t line[201], pw[33], out[300]; size_t n; any(con); TXT(pw) httpCheckPassword(con, pw, Frama_C_interval(0, 2)); any(con); TXT(line) httpParseAuthorizationField(con, line); any(con); httpAddAuthenticateField(con, out); any(con); httpGenerateNonce(&srv, out, &n); any(con); httpVerifyNonce(&srv, PTR, PTR);
}
