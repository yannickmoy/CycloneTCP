/* Credentials of every length up to one past the accepted limit (each string ends exactly where its memory ends), any reply, any state.
   Characters are taken in 1..127: the code copies and encodes them without looking at their value.
   CRAM-MD5 is disabled in this configuration: only the stub of smtpClientCramMd5Auth is analysed. */
#include <__fc_builtin.h>
#include "core/net.h"
#include "smtp/smtp_client.h"
#include "smtp/smtp_client_auth.h"
#include "smtp/smtp_client_misc.h"
#include "encoding/base64.h"
#include "@WORK@/ctx/cstr.h"
#define NDET Frama_C_interval(0, 1)
#define ANYERR (NDET ? NO_ERROR : Frama_C_interval(1, 600))
#define UNK(x) Frama_C_make_unknown((char *) &x, sizeof(x))
static SmtpClientContext cx; static char_t u[400], p[400];
error_t smtpClientFormatCommand(SmtpClientContext *c, const char_t *command, const char_t *argument) { size_t k = strlen(command); if(NDET) return Frama_C_interval(1, 600); Frama_C_make_unknown(c->buffer, k + 3); c->commandLen = k + 2; return NO_ERROR; }
error_t smtpClientSendCommand(SmtpClientContext *c, SmtpClientReplyCallback callback) { c->replyCode = Frama_C_interval(0, 999); return ANYERR; }
void smtpClientChangeState(SmtpClientContext *c, SmtpClientState s) { c->state = s; } error_t smtpClientCheckTimeout(SmtpClientContext *c) { return ANYERR; }
/* base64Encode, from its body: reads inputLen bytes, writes 4 * ceil(inputLen / 3) characters and a NUL. */
void base64Encode(const void *input, size_t inputLen, char_t *output, size_t *outputLen)
{ size_t n = (inputLen + 2) / 3 * 4; if(inputLen > 0) { char_t c = ((const char_t *) input)[inputLen - 1], d = ((const char_t *) input)[0]; if(output) memset(output, Frama_C_interval(43, 122), n); } if(output) output[n] = 0; if(outputLen) *outputLen = n; }
#define STATE cx.state = Frama_C_interval(0, 20); cx.bufferPos = 0;
static void login(int i) { STATE smtpClientLoginAuth(&cx, u + 399 - i, p + 390); STATE smtpClientLoginAuth(&cx, u + 390, p + 399 - i); STATE smtpClientLoginAuth(&cx, u + 399 - i, p + i); }
static void one(int i, int j) { STATE smtpClientPlainAuth(&cx, u + 399 - i, p + 399 - j); }
static void plain(int i) { int j; //@ loop unroll 400;
   for(j = 372 - 2 * i < 0 ? 0 : 372 - 2 * i; j >= 0; j -= (j > 12 ? 8 : 1)) one(i, j); }
void eva_main(void)
{
   int i; //@ loop unroll 400;
   for(i = 0; i < 399; i++) { u[i] = Frama_C_interval(1, 127); p[i] = Frama_C_interval(1, 127); } u[399] = 0; p[399] = 0;
   STATE smtpClientCramMd5Auth(&cx, u + 390, p + 390);
   //@ loop unroll 400;
   for(i = 0; i <= 399; i++) login(i);
   //@ loop unroll 400;
   for(i = 0; i <= 190; i++) plain(i);
   STATE smtpClientPlainAuth(&cx, u, p);
}
