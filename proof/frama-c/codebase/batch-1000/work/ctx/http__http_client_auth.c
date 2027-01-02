// LINK: http/http_common.c
// EVAX: -eva-split-return auto
/* Any request buffer, credentials and server challenge. */
#include <__fc_builtin.h>
#include "core/net.h"
#include "http/http_client.h"
#include "http/http_client_auth.h"
#include "http/http_common.h"
#include "@WORK@/ctx/cstr.h"
#define NDET Frama_C_interval(0, 1)
#define ANYERR (NDET ? NO_ERROR : Frama_C_interval(1, 600))
#define UNK(x) Frama_C_make_unknown((char *) &x, sizeof(x))
#define TXT(x) { UNK(x); x[sizeof(x) - 1] = 0; }
static HttpClientContext cx; static error_t rnd(uint8_t *data, size_t length) { Frama_C_make_unknown((char *) data, length); return ANYERR; }
static void hInit(void *c) { } static void hUpdate(void *c, const void *data, size_t length) { uint8_t a; if(length > 0) { a = ((const uint8_t *) data)[0]; a = ((const uint8_t *) data)[length - 1]; } } static void hFinal(void *c, uint8_t *digest) { Frama_C_make_unknown((char *) digest, 16); }
const HashAlgo md5HashAlgo = {.name = "MD5", .digestSize = 16, .init = hInit, .update = hUpdate, .final = hFinal};
void base64Encode(const void *input, size_t inputLen, char_t *output, size_t *outputLen) { size_t n = (inputLen + 2) / 3 * 4; if(output) { Frama_C_make_unknown(output, n + 1); output[n] = 0; } if(outputLen) *outputLen = n; }
static void any(void) { HttpClientAuthParams *a = &cx.authParams; a->allowedModes = Frama_C_interval(0, 3); a->selectedMode = Frama_C_interval(0, 2); TXT(a->username) TXT(a->password) TXT(a->realm) TXT(a->nonce) TXT(a->cnonce) TXT(a->opaque) a->qop = Frama_C_interval(0, 2); a->algorithm = NDET ? NULL : &md5HashAlgo; UNK(a->nc); a->stale = NDET; cx.randCallback = NDET ? NULL : rnd; UNK(cx.buffer); UNK(cx.bufferLen); TXT(cx.method) }
void eva_main(void)
{
   static char_t v[201], r[65]; HttpParam q; HttpWwwAuthenticateHeader h; any(); httpClientInitAuthParams(&cx.authParams); any(); httpClientFormatAuthorizationField(&cx); any(); TXT(v) httpClientParseWwwAuthenticateField(&cx, v);
   q.value = v; q.valueLen = Frama_C_interval(0, 200); UNK(h.mode); UNK(h.qop); httpClientParseQopParam(&q, &h); httpClientParseAlgorithmParam(&q, &h); any(); httpClientComputeDigest(&cx.authParams, cx.method, Frama_C_interval(0, 8), v, Frama_C_interval(0, 200), r);
}
