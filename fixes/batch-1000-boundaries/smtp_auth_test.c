#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "core/net.h"
#include "smtp/smtp_client.h"
#include "smtp/smtp_client_auth.h"
#include "smtp/smtp_client_misc.h"
static int step; static size_t sent;
error_t smtpClientFormatCommand(SmtpClientContext *c, const char_t *a, const char_t *b) { strcpy(c->buffer, a); return NO_ERROR; }
error_t smtpClientSendCommand(SmtpClientContext *c, SmtpClientReplyCallback cb) { sent = c->commandLen; if(sent > SMTP_CLIENT_BUFFER_SIZE) { printf("OVERFLOW: %zu bytes + NUL written to a %zu byte buffer\n", sent, sizeof(c->buffer)); exit(1); } step++; c->replyCode = (step == LAST) ? 235 : 334; strcpy(c->buffer, "334 PDEyMzQ+"); return NO_ERROR; }
void smtpClientChangeState(SmtpClientContext *c, SmtpClientState s) { c->state = s; }
error_t smtpClientCheckTimeout(SmtpClientContext *c) { return NO_ERROR; }
error_t hmacCompute(const HashAlgo *h, const void *k, size_t kl, const void *d, size_t dl, uint8_t *o) { extern int puts(const char *); memset(o, 0xA5, 16); return NO_ERROR; } const HashAlgo md5HashAlgo;
int main(int argc, char **argv)
{
   int n = atoi(argv[1]); SmtpClientContext *c = calloc(1, sizeof(*c)); char *u = malloc(n + 1), *p = malloc(n + 1); memset(u, 'u', n); u[n] = 0; memset(p, 'p', n); p[n] = 0; c->state = SMTP_CLIENT_STATE_CONNECTED;
   int e = AUTH(c, u, p); printf("%s, %d characters -> error %d, last command %zu bytes\n", AUTHNAME, n, e, sent); return 0;
}
