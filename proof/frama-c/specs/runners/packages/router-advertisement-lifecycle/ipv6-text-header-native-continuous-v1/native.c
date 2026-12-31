#include "core/net.h"
#include "ipv6/ipv6.h"
#include <assert.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const struct { uint16_t words[8]; const char *text; } cases[] = {
 {{0,0,0,0,0,0,0,0},"::"},
 {{1,2,3,4,5,6,7,8},"1:2:3:4:5:6:7:8"},
 {{0,0,0,0,0,0,0,1},"::1"},
 {{0x2001,0xdb8,0,0,0,0,0,0},"2001:db8::"},
 {{0x2001,0xdb8,0,0,1,0,0,1},"2001:db8::1:0:0:1"},
 {{1,0,2,3,4,5,6,7},"1:0:2:3:4:5:6:7"},
 {{0xffff,0xffff,0xffff,0xffff,0xffff,0xffff,0xffff,0xffff},"ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff"},
 {{0x1234,0xabcd,0,1,2,3,4,5},"1234:abcd:0:1:2:3:4:5"},
 {{0,0,1,0,0,0,2,3},"0:0:1::2:3"}
};
static void header_call(void) {
 Ipv6Header header={0}; header.version=6; header.trafficClassH=0xa; header.trafficClassL=0xb;
 header.flowLabelH=0xc; header.flowLabelL=HTONS(0x1234); header.payloadLen=HTONS(0x0102); header.nextHeader=17; header.hopLimit=64;
 header.srcAddr.w[0]=HTONS(0x2001); header.srcAddr.w[1]=HTONS(0xdb8); header.srcAddr.w[7]=HTONS(1); header.destAddr.w[7]=HTONS(1);
 Ipv6Header before=header; ipv6DumpHeader(&header); assert(memcmp(&header,&before,sizeof(header))==0);
}
int main(int argc,char **argv) {
 assert(argc==2);
 if(!strcmp(argv[1],"matrix")) {
  char *static_buffer=NULL;
  for(size_t k=0;k<sizeof(cases)/sizeof(cases[0]);k++) {
   Ipv6Addr address; unsigned char guarded[48]; memset(guarded,0xa5,sizeof(guarded));
   for(size_t i=0;i<8;i++) address.w[i]=HTONS(cases[k].words[i]);
   /* One asymmetric case is written as literal network bytes independently of HTONS. */
   if(k==7) for(size_t i=0;i<8;i++) { address.b[2*i]=(uint8_t)(cases[k].words[i]>>8); address.b[2*i+1]=(uint8_t)cases[k].words[i]; }
   Ipv6Addr before=address; char *out=(char*)guarded+4;
   assert(ipv6AddrToString(&address,out)==out); assert(strcmp(out,cases[k].text)==0);
   for(size_t i=0;i<4;i++) assert(guarded[i]==0xa5 && guarded[44+i]==0xa5);
   assert(memcmp(&address,&before,sizeof(address))==0);
   char *actual=ipv6AddrToString(&address,NULL); assert(actual && strcmp(actual,cases[k].text)==0);
   if(static_buffer) assert(actual==static_buffer); else static_buffer=actual;
   assert(memcmp(&address,&before,sizeof(address))==0);
  }
  puts("MATRIX formatter=18");
 } else if(!strcmp(argv[1],"readonly")) {
  const Ipv6Addr zero= {.w={0}}; char out[40]; assert(ipv6AddrToString(&zero,out)==out && strcmp(out,"::")==0); puts("READONLY formatter=1");
 } else if(!strcmp(argv[1],"header")) { header_call(); puts("HEADER primary=1");
 } else if(!strcmp(argv[1],"error")) {
  assert(freopen("/dev/full","w",stderr)); assert(setvbuf(stderr,NULL,_IONBF,0)==0); header_call(); (void)fflush(stderr); assert(ferror(stderr)); puts("ERROR primary=1 observed_stdio_error=1");
 } else if(!strcmp(argv[1],"false-text")) {
  const Ipv6Addr zero= {.w={0}}; char out[40]; (void)ipv6AddrToString(&zero,out); assert(!"FALSE_TEXT");
 } else if(!strcmp(argv[1],"false-header")) { header_call(); assert(!"FALSE_HEADER");
 } else return 99;
 return 0;
}
