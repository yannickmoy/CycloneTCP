// LINK: ppp/lcp.c ppp/ipcp.c ppp/ipv6cp.c ../Common/cpu_endian.c
/* Packets of every length up to 1504 bytes, each in a buffer that ends at its last byte. */
#include <__fc_builtin.h>
#include "core/net.h"
#include "core/net_mem.h"
#include "ppp/ppp.h"
#include "ppp/ppp_misc.h"
#include "ppp/lcp.h"
#include "@WORK@/ctx/netbuf.h"
#define TOP 1504
NetBuffer *pppAllocBuffer(size_t length, size_t *offset) { return nbNew(length, PPP_FRAME_HEADER_SIZE, offset); }
/*@ terminates \true; exits \false; assigns \result \from \nothing; */ error_t pppSendFrame(NetInterface *interface, NetBuffer *buffer, size_t offset, uint16_t protocol);
static uint8_t mem[TOP]; static PppContext ctx; static NetInterface nif; static PppSettings set;
static void any(void) { Frama_C_make_unknown((char *) &ctx.peerConfig, sizeof(ctx.peerConfig)); Frama_C_make_unknown((char *) &ctx.localConfig, sizeof(ctx.localConfig)); Frama_C_make_unknown((char *) mem, TOP);
   ctx.settings.authProtocol = Frama_C_interval(0, 3); ctx.interface = &nif; nif.pppContext = &ctx; }
void eva_main(void)
{
   size_t l, i, n; uint8_t *p, id = Frama_C_interval(0, 255); uint16_t proto = Frama_C_interval(0, 65535);
   static const uint8_t codes[] = {PPP_CODE_CONFIGURE_ACK, PPP_CODE_CONFIGURE_NAK, PPP_CODE_CONFIGURE_REJ}; static const uint16_t protos[] = {PPP_PROTOCOL_LCP, PPP_PROTOCOL_IPCP, PPP_PROTOCOL_IPV6CP, 0};
   //@ loop unroll 2;
   for(nbFail = 0; nbFail < 2; nbFail++)
   {
      any(); pppSendTerminateReq(&ctx, id, proto); pppSendTerminateAck(&ctx, id, proto);
      //@ loop unroll 1510;
      for(l = 4; l <= TOP; l++)
      {
         any(); p = mem + TOP - l; p[2] = l >> 8; p[3] = l & 255;
         pppSendCodeRej(&ctx, (PppPacket *) p, id, proto); pppSendEchoRep(&ctx, (PppEchoPacket *) p, proto); pppSendProtocolRej(&ctx, id, proto, p + 4, l - 4);
      }
      /* Replies to short option lists, with the real parsers: up to three options of 2 to 8 bytes; longer lists are covered by WP. */
      //@ loop unroll 20;
      for(l = 0; l < 12; l++)
      {
         //@ loop unroll 10;
         for(n = 2; n <= 8; n++)
         {
            size_t len = 4 + n * (1 + l / 4) ; any(); p = mem + TOP - len; p[2] = 0; p[3] = len;
            //@ loop unroll 3;
            for(i = 4; i < len; i += n) p[i + 1] = n;
            if(l % 4 == 3) pppSendConfigureAckNak(&ctx, (PppConfigurePacket *) p, 0, PPP_CODE_CONFIGURE_REJ);
            else { //@ loop unroll 3;
               for(i = 0; i < 3; i++) pppSendConfigureAckNak(&ctx, (PppConfigurePacket *) p, protos[l % 4], codes[i]); }
         }
      }
   }
   //@ loop unroll 260;
   for(n = 0; n <= 255; n++) { static uint8_t out[300]; static uint8_t val[256]; Frama_C_make_unknown((char *) val, 256); Frama_C_make_unknown((char *) out, 300); ((PppConfigurePacket *) out)->length = 40; pppAddOption((PppConfigurePacket *) out, id, val + 256 - n, n); }
}
