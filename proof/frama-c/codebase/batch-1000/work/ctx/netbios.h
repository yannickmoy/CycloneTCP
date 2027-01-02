// LINK: netbios/nbns_client.c netbios/nbns_responder.c netbios/nbns_common.c dns/dns_cache.c ../Common/cpu_endian.c
/* NetBIOS name service: every message enters through the real nbnsProcessMessage. The sizes below cover each
   length test on both sides (header 12, name 47, question 51, record 57, address 63); the buffer ends exactly at the last byte. */
#include "core/net.h"
#include "core/net_mem.h"
#include "netbios/nbns_client.h"
#include "netbios/nbns_responder.h"
#include "netbios/nbns_common.h"
#include "dns/dns_cache.h"
#include "ipv4/ipv4_misc.h"
#include "@WORK@/ctx/netbuf.h"
NetBuffer *udpAllocBuffer(size_t length, size_t *offset) { return nbNew(length, 44, offset); }
/*@ terminates \true; exits \false; assigns \result \from \nothing; */ error_t udpSendBuffer(NetContext *context, NetInterface *interface, const IpAddr *srcIpAddr, uint16_t srcPort, const IpAddr *destIpAddr, uint16_t destPort, NetBuffer *buffer, size_t offset, NetTxAncillary *ancillary);
/*@ requires \valid(addr); terminates \true; exits \false; assigns \result, *addr \from \nothing; ensures \initialized(addr); */ error_t ipv4GetBroadcastAddr(NetInterface *interface, Ipv4Addr *addr);
/*@ terminates \true; exits \false; assigns \nothing; */ void osDelayTask(systime_t delay);
static NetContext net; static NetInterface nif;
static void text(char_t *s, size_t n) { Frama_C_make_unknown(s, n); s[n - 1] = 0; }
static void any(void)
{
   int i; Frama_C_make_unknown((char *) &net.dnsCache, sizeof(net.dnsCache)); text(nif.hostname, sizeof(nif.hostname)); Frama_C_make_unknown((char *) &nif.ipv4Context.addrList, sizeof(nif.ipv4Context.addrList));
   Frama_C_make_unknown((char *) &nif.macAddr, sizeof(nif.macAddr)); nif.netContext = &net;
   //@ loop unroll 16;
   for(i = 0; i < DNS_CACHE_SIZE; i++) { net.dnsCache[i].interface = &nif; text(net.dnsCache[i].name, sizeof(net.dnsCache[i].name)); }
}
#include "@WORK@/ctx/strcpy.h"
void eva_main(void)
{
   static const uint8_t sizes[] = {0, 11, 12, 46, 47, 48, 50, 51, 52, 56, 57, 58, 62, 63, 64, 80}; size_t n, offset; IpPseudoHeader ph; UdpHeader udp; NetRxAncillary anc; static char_t name[80]; IpAddr addr;
   Frama_C_make_unknown((char *) &ph, sizeof(ph)); Frama_C_make_unknown((char *) &udp, sizeof(udp)); Frama_C_make_unknown((char *) &anc, sizeof(anc)); text(name, sizeof(name));
   //@ loop unroll 100;
   for(n = 0; n < sizeof(sizes); n++)
   {
      int k; NetBuffer *b; uint8_t *m;
      /* Bytes 54-55 hold the record length: below 6, 6 up to what fits, more than fits, 256 and above. Together these are all values. */
      //@ loop unroll 4;
      for(k = 0; k < 4; k++)
      {
         int room = sizes[n] - 56; nbFail = 0; any(); b = nbNew(sizes[n], 0, &offset);
         if(sizes[n] >= 56)
         {
            m = netBufferAt(b, 0, 0); if(k == 1 && room < 6) continue;
            m[54] = k == 3 ? Frama_C_interval(1, 255) : 0;
            m[55] = k == 0 ? Frama_C_interval(0, 5) : k == 1 ? Frama_C_interval(6, room) : k == 2 ? Frama_C_interval(room < 6 ? 6 : room + 1, 255) : Frama_C_interval(0, 255);
         }
         else if(k > 0) break;
         nbnsProcessMessage(&nif, &ph, &udp, b, 0, &anc, NULL);
      }
   }
   //@ loop unroll 2;
   for(nbFail = 0; nbFail < 2; nbFail++) { any(); nbnsResolve(&nif, name, &addr); any(); n = Frama_C_interval(0, DNS_CACHE_SIZE - 1); net.dnsCache[n].interface = &nif; nbnsSendQuery(&net.dnsCache[n]); }
}
