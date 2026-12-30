#define _DEFAULT_SOURCE 1
#include <unistd.h>
#include "core/net.h"
#include "mdns/mdns_responder_misc.h"
#include "dns_sd/dns_sd_responder_misc.h"
#include <assert.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static unsigned checks;
static void unchanged(const void *old, const void *now, size_t total, size_t off, size_t size)
{
   assert(memcmp(old, now, off) == 0);
   assert(memcmp((const unsigned char *) old + off + size,
      (const unsigned char *) now + off + size, total - off - size) == 0);
}
static void host(const char *input, const char *expected)
{
   MdnsResponderContext c, old;
   if(strlen(input) > MDNS_RESPONDER_MAX_HOSTNAME_LEN) return;
   memset(&c, 0xa5, sizeof(c)); strcpy(c.hostname, input); memcpy(&old, &c, sizeof(c));
   mdnsResponderChangeHostname(&c);
   assert(strlen(c.hostname) <= MDNS_RESPONDER_MAX_HOSTNAME_LEN);
   assert(strcmp(c.hostname, input) != 0);
   if(expected) assert(strcmp(c.hostname, expected) == 0);
   unchanged(&old, &c, sizeof(c), offsetof(MdnsResponderContext, hostname), sizeof(c.hostname));
   checks++;
}
static void instance(const char *input, const char *expected)
{
   DnsSdResponderService s, old;
   if(strlen(input) > DNS_SD_MAX_INSTANCE_NAME_LEN) return;
   memset(&s, 0xa5, sizeof(s)); strcpy(s.instanceName, input); memcpy(&old, &s, sizeof(s));
   dnsSdResponderChangeInstanceName(&s);
   assert(strlen(s.instanceName) <= DNS_SD_MAX_INSTANCE_NAME_LEN);
   assert(strcmp(s.instanceName, input) != 0);
   if(expected) assert(strcmp(s.instanceName, expected) == 0);
   unchanged(&old, &s, sizeof(s), offsetof(DnsSdResponderService, instanceName), sizeof(s.instanceName));
   checks++;
}
int main(int argc, char **argv)
{
   unsigned mode = argc > 1 ? (unsigned) strtoul(argv[1], NULL, 10) : 0;
   char h[MDNS_RESPONDER_MAX_HOSTNAME_LEN + 1];
   char s[DNS_SD_MAX_INSTANCE_NAME_LEN + 1];
   if(mode == 1) { memset(h, 'x', sizeof(h)-1); h[sizeof(h)-1]=0; host(h,NULL); }
   else if(mode == 2) { memset(s, 'x', sizeof(s)-1); s[sizeof(s)-1]=0; instance(s,NULL); }
   else if(mode == 3) { host("x4294967295", "x4294967296"); }
   else if(mode == 4) { instance("x (4294967295)", "x (4294967296)"); }
   else if(mode == 5) { host("99999999", NULL); }
   else
   {
      size_t n; unsigned k;
      host("", "2"); host("9", MDNS_RESPONDER_MAX_HOSTNAME_LEN==1 ? "2" : "10");
      if(MDNS_RESPONDER_MAX_HOSTNAME_LEN>=6) {host("host", "host2");host("host9", "host10");host("h009", "h010");}
      if(MDNS_RESPONDER_MAX_HOSTNAME_LEN>=11) host("x2147483648", "x2147483649");
      if(MDNS_RESPONDER_MAX_HOSTNAME_LEN>=11) host("x4294967295", "x4294967296");
      if(DNS_SD_MAX_INSTANCE_NAME_LEN>=9) {instance("host", "host (2)");instance("host (9)", "host (10)");instance("x (009)", "x (010)");instance("x)","x) (2)");}
      if(DNS_SD_MAX_INSTANCE_NAME_LEN>=14) instance("x (4294967295)", "x (4294967296)");
      for(n=0;n<=MDNS_RESPONDER_MAX_HOSTNAME_LEN;n++)
      {
         memset(h,'x',n); h[n]=0; host(h,NULL);
         memset(h,'9',n); h[n]=0; host(h,NULL);
      }
      for(n=0;n<=DNS_SD_MAX_INSTANCE_NAME_LEN;n++)
      {
         memset(s,'x',n); s[n]=0; instance(s,NULL);
         if(n>=4) {s[0]=' ';s[1]='(';memset(s+2,'9',n-3);s[n-1]=')';instance(s,NULL);}
      }
      //Truncation of valid UTF-8 must retain complete characters
      if(MDNS_RESPONDER_MAX_HOSTNAME_LEN >= 2)
      {
         MdnsResponderContext c;
         memset(&c,0,sizeof(c));
         for(n=0;n+1<MDNS_RESPONDER_MAX_HOSTNAME_LEN;n+=2)
         {c.hostname[n]=(char)0xc3;c.hostname[n+1]=(char)0xa9;}
         c.hostname[n]=0;
         mdnsResponderChangeHostname(&c);
         for(n=0;(unsigned char)c.hostname[n]==0xc3;n+=2)
            assert((unsigned char)c.hostname[n+1]==0xa9);
         assert(c.hostname[n]=='2'&&c.hostname[n+1]==0);checks++;
      }
      if(DNS_SD_MAX_INSTANCE_NAME_LEN >= 2)
      {
         DnsSdResponderService d;
         memset(&d,0,sizeof(d));
         for(n=0;n+1<DNS_SD_MAX_INSTANCE_NAME_LEN;n+=2)
         {d.instanceName[n]=(char)0xc3;d.instanceName[n+1]=(char)0xa9;}
         d.instanceName[n]=0;
         dnsSdResponderChangeInstanceName(&d);
         for(n=0;(unsigned char)d.instanceName[n]==0xc3;n+=2)
            assert((unsigned char)d.instanceName[n+1]==0xa9);
         assert(strcmp(d.instanceName+n,DNS_SD_MAX_INSTANCE_NAME_LEN>=4?" (2)":"2")==0);checks++;
      }
      //Repeated conflict handling must keep making progress within both capacities
      memset(h,'x',sizeof(h)-1);h[sizeof(h)-1]=0;
      memset(s,'x',sizeof(s)-1);s[sizeof(s)-1]=0;
      for(k=0;k<100;k++)
      {
         MdnsResponderContext c; DnsSdResponderService d;
         host(h,NULL);instance(s,NULL);
         memset(&c,0,sizeof(c));strcpy(c.hostname,h);mdnsResponderChangeHostname(&c);strcpy(h,c.hostname);
         memset(&d,0,sizeof(d));strcpy(d.instanceName,s);dnsSdResponderChangeInstanceName(&d);strcpy(s,d.instanceName);
      }
   }
   printf("CHECKS=%u HOST_MAX=%u INSTANCE_MAX=%u\n",checks,(unsigned)MDNS_RESPONDER_MAX_HOSTNAME_LEN,(unsigned)DNS_SD_MAX_INSTANCE_NAME_LEN);
   return 0;
}
