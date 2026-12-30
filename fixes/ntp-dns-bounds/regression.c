#define _DEFAULT_SOURCE 1
#include <unistd.h>
#include "core/net.h"
#include "ntp/ntp_debug.h"
#include "dns/dns_debug.h"
#include "dns_sd/dns_sd_responder_misc.h"
#include "mdns/mdns_common.h"
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static unsigned checks;
static void ntp_tails(void)
{
   size_t n;
   for(n = 0; n <= 64; n++)
   {
      uint8_t *p = calloc(1, n ? n : 1);
      assert(p);
      if(n >= 4) p[3] = 4;
      ntpDumpExtensions(p, n);
      free(p);
      checks++;
   }
}
static void ntp_poll(void)
{
   unsigned n;
   NtpHeader h;
   memset(&h, 0, sizeof(h));
   for(n = 0; n <= 255; n++)
   {
      h.poll = n;
      ntpDumpPacket(&h, sizeof(h));
      checks++;
   }
   ntpDumpPacket(NULL, 0);
}
static void dns_srv(void)
{
   size_t n;
   for(n = 0; n <= 8; n++)
   {
      size_t off = sizeof(DnsHeader) + 1;
      size_t size = off + sizeof(DnsResourceRecord) + n;
      DnsHeader *h = calloc(1, size);
      DnsResourceRecord *r;
      assert(h);
      r = (DnsResourceRecord *) ((uint8_t *) h + off);
      r->rtype = HTONS(DNS_RR_TYPE_SRV);
      r->rclass = HTONS(DNS_RR_CLASS_IN);
      r->rdlength = htons(n);
      assert(dnsDumpResourceRecord(h, size, sizeof(DnsHeader)) == (n < 7 ? 0 : size));
      free(h);
      checks++;
   }
}
static void srv_compare(void)
{
   NetInterface interface;
   MdnsResponderContext responder;
   DnsSdResponderService service;
   const uint8_t wanted[6] = {0x12, 0x34, 0x56, 0x78, 0x9a, 0xbc};
   size_t n, k;
   memset(&interface, 0, sizeof(interface));
   memset(&responder, 0, sizeof(responder));
   memset(&service, 0, sizeof(service));
   interface.mdnsResponderContext = &responder;
   strcpy(responder.hostname, "x");
   service.priority = 0x1234;
   service.weight = 0x5678;
   service.port = 0x9abc;
   for(n = 0; n <= 6; n++)
   {
      DnsResourceRecord *r = calloc(1, sizeof(*r) + n);
      assert(r);
      r->rtype = HTONS(DNS_RR_TYPE_SRV);
      r->rclass = HTONS(DNS_RR_CLASS_IN);
      r->rdlength = htons(n);
      memcpy(r->rdata, wanted, n);
      //An exhausted equal prefix needs neither message nor target storage
      assert(dnsSdResponderCompareSrvRecord(&interface, &service, NULL, r) == -1);
      checks++;
      for(k = 0; k < n; k++)
      {
         r->rdata[k]--;
         assert(dnsSdResponderCompareSrvRecord(&interface, &service, NULL, r) == -1);
         r->rdata[k] += 2;
         assert(dnsSdResponderCompareSrvRecord(&interface, &service, NULL, r) == 1);
         r->rdata[k]--;
         checks += 2;
      }
      free(r);
   }
   {
      size_t off = sizeof(DnsHeader), nameLen;
      uint8_t data[128] = {0};
      MdnsMessage m;
      DnsSrvResourceRecord *r = (DnsSrvResourceRecord *) (data + off);
      memset(&m, 0, sizeof(m));
      m.dnsHeader = (DnsHeader *) data;
      nameLen = mdnsEncodeName("", "x", ".local", r->target);
      assert(nameLen > 0);
      m.length = off + sizeof(*r) + nameLen;
      r->rtype = HTONS(DNS_RR_TYPE_SRV);
      r->rclass = HTONS(DNS_RR_CLASS_IN);
      r->rdlength = htons(6 + nameLen);
      memcpy((uint8_t *) r + sizeof(DnsResourceRecord), wanted, 6);
      assert(dnsSdResponderCompareSrvRecord(&interface, &service, &m, (DnsResourceRecord *) r) == 0);
      r->rdlength = HTONS(7);
      assert(dnsSdResponderCompareSrvRecord(&interface, &service, &m, (DnsResourceRecord *) r) != 0);
      checks += 2;
   }
}
int main(int argc, char **argv)
{
   unsigned mode = argc > 1 ? (unsigned) strtoul(argv[1], NULL, 10) : 0;
   if(mode == 0 || mode == 1) ntp_tails();
   if(mode == 0 || mode == 2) ntp_poll();
   if(mode == 0 || mode == 3) dns_srv();
   if(mode == 0 || mode == 4) srv_compare();
   printf("CHECKS=%u\n", checks);
   return 0;
}
