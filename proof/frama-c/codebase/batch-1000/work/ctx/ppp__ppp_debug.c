// LINK: ../Common/cpu_endian.c
// EVAX: -eva-use-spec lcpDumpOptions,ipcpDumpOptions,ipv6cpDumpOptions
/* Packets of every length up to 1504 bytes (PPP_DEFAULT_MRU + header). The buffer ends exactly at the packet's declared length l, and the received
   length is any value >= l; a second case covers every rejected header. Option loops are used through their contracts (proved by WP). */
#include <__fc_builtin.h>
#include "core/net.h"
#include "ppp/ppp.h"
#include "ppp/ppp_debug.h"
#define TOP 1504
static uint8_t mem[TOP];
static void all(const PppPacket *p, size_t length) { PppProtocol protos[] = {PPP_PROTOCOL_LCP, PPP_PROTOCOL_IPCP, PPP_PROTOCOL_IPV6CP, PPP_PROTOCOL_PAP, PPP_PROTOCOL_CHAP, 0}; int i;
   //@ loop unroll 6;
   for(i = 0; i < 6; i++) pppDumpPacket(p, length, protos[i]); }
void eva_main(void)
{
   size_t l; uint8_t *p;
   //@ loop unroll 1510;
   for(l = 0; l <= TOP; l++)
   {
      Frama_C_make_unknown((char *) mem, TOP); p = mem + TOP - l;
      if(l >= 4) { p[2] = l >> 8; p[3] = l & 255; all((PppPacket *) p, Frama_C_interval(l, TOP)); }
      else all((PppPacket *) p, l);
   }
   /* Rejected headers, with only 4 readable bytes: declared length above the received one (each value up to 1535, then all larger ones together) or below 4. */
   p = mem + TOP - 4;
   //@ loop unroll 1540;
   for(l = 1; l < 1536; l++) { Frama_C_make_unknown((char *) mem, TOP); p[2] = l >> 8; p[3] = l & 255; all((PppPacket *) p, Frama_C_interval(0, l - 1 < TOP ? l - 1 : TOP)); }
   //@ loop unroll 260;
   for(l = 6; l < 256; l++) { Frama_C_make_unknown((char *) mem, TOP); p[2] = l; all((PppPacket *) p, Frama_C_interval(0, TOP)); }
   Frama_C_make_unknown((char *) mem, TOP); p[2] = 0; p[3] = Frama_C_interval(0, 3); all((PppPacket *) p, Frama_C_interval(0, TOP));
}
