#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "core/net.h"
#include "core/net_mem.h"
#include "ppp/ppp.h"
#include "ppp/ppp_misc.h"
#include "ppp/lcp.h"
void *osAllocMem(size_t n) { return malloc(n); }
void osFreeMem(void *p) { free(p); }
static size_t sent;
error_t pppSendFrame(NetInterface *i, NetBuffer *b, size_t off, uint16_t p) { sent = netBufferGetLength(b) - off; return NO_ERROR; }
int main(int argc, char **argv)
{
   static PppContext ctx; static NetInterface nif; static uint8_t pkt[1600]; size_t len = atoi(argv[1]), pos = 4, o; PppConfigurePacket *p = (PppConfigurePacket *) pkt; NetBuffer *b; error_t e;
   ctx.interface = &nif; p->code = 1; p->identifier = 7; p->length = htons(len);
   while(pos < len) { size_t n = len - pos > 100 ? 50 : len - pos; pkt[pos] = 200; pkt[pos + 1] = n; memset(pkt + pos + 2, 0xAA, n - 2); pos += n; }
   b = pppAllocBuffer(len + 1, &o); if(b == NULL) { puts("allocation failed"); return 1; }
   printf("request %zu: reply buffer has %u chunk(s), first holds %u bytes after a %zu-byte header\n", len, b->chunkCount, b->chunk[0].length, (size_t) ((uint8_t *) b->chunk[0].address - (uint8_t *) b)); fflush(stdout); netBufferFree(b);
   e = pppSendConfigureAckNak(&ctx, p, PPP_PROTOCOL_LCP, PPP_CODE_CONFIGURE_REJ); printf("   result %d, sent %zu bytes, no overflow\n", e, sent); return 0;
}
