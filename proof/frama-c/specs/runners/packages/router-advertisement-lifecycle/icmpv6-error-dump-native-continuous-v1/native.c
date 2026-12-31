/* Finite actual DEBUG stdio observations, no logger substitute. */
#include "core/net.h"
#include "ipv6/icmpv6.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
static void header(unsigned k) {
 Icmpv6DestUnreachableMessage m;
 m.type=(uint8_t)(1+k);m.code=(uint8_t)(7+k);m.checksum=htons((uint16_t)(0x1234+k));
 icmpv6DumpDestUnreachableMessage(&m);
 assert(m.type==(uint8_t)(1+k) && m.code==(uint8_t)(7+k) && m.checksum==htons((uint16_t)(0x1234+k)));
}
static void echo(unsigned k) {
 Icmpv6PacketTooBigMessage m;
 m.type=(uint8_t)(2+k);m.code=(uint8_t)k;m.checksum=htons((uint16_t)(0xABCD+k));m.mtu=htonl((uint32_t)(0x01020304+k));
 icmpv6DumpPacketTooBigMessage(&m);
 assert(m.type==(uint8_t)(2+k) && m.code==(uint8_t)k && m.checksum==htons((uint16_t)(0xABCD+k)));
 assert(m.mtu==htonl((uint32_t)(0x01020304+k)));
}
int main(int argc,char **argv) {
 unsigned j;
 assert(argc==2);
 if(strcmp(argv[1],"matrix")==0) {
  static const unsigned cases[]={0,1,7,127,255,256,65535};
  for(j=0;j<sizeof(cases)/sizeof(cases[0]);j++){header(cases[j]);echo(cases[j]);}
  assert(!ferror(stderr));puts("MATRIX primary=14");
 } else if(strcmp(argv[1],"readonly")==0) {
  static const Icmpv6DestUnreachableMessage h={1,7,HTONS(0x1234),0};
  static const Icmpv6PacketTooBigMessage e={2,0,HTONS(0xABCD),HTONL(0x01020304)};
  icmpv6DumpDestUnreachableMessage(&h);icmpv6DumpPacketTooBigMessage(&e);assert(!ferror(stderr));puts("READONLY primary=2");
 } else if(strcmp(argv[1],"error")==0) {
  assert(freopen("/dev/full","w",stderr)!=NULL);assert(setvbuf(stderr,NULL,_IONBF,0)==0);
  header(0);echo(0);assert(ferror(stderr));puts("ERROR primary=2 observed_stdio_error=1");
 } else if(strcmp(argv[1],"false-dest")==0) {
  header(0);assert(!"FALSE_DEST");
 } else if(strcmp(argv[1],"false-big")==0) {
  echo(0);assert(!"FALSE_BIG");
 } else return 2;
 return 0;
}
