/* Finite actual DEBUG stdio observations, no logger substitute. */
#include "core/net.h"
#include "ipv6/icmpv6.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
static void header(unsigned k) {
 Icmpv6Header m;
 m.type=(uint8_t)(128+k);m.code=(uint8_t)(7+k);m.checksum=htons((uint16_t)(0x1234+k));
 icmpv6DumpMessage(&m);
 assert(m.type==(uint8_t)(128+k) && m.code==(uint8_t)(7+k) && m.checksum==htons((uint16_t)(0x1234+k)));
}
static void echo(unsigned k) {
 Icmpv6EchoMessage m;
 m.type=(uint8_t)(129+k);m.code=(uint8_t)k;m.checksum=htons((uint16_t)(0xABCD+k));m.identifier=htons((uint16_t)(0x0102+k));m.sequenceNumber=htons((uint16_t)(0xFEDC+k));
 icmpv6DumpEchoMessage(&m);
 assert(m.type==(uint8_t)(129+k) && m.code==(uint8_t)k && m.checksum==htons((uint16_t)(0xABCD+k)));
 assert(m.identifier==htons((uint16_t)(0x0102+k)) && m.sequenceNumber==htons((uint16_t)(0xFEDC+k)));
}
int main(int argc,char **argv) {
 unsigned j;
 assert(argc==2);
 if(strcmp(argv[1],"matrix")==0) {
  static const unsigned cases[]={0,1,7,127,255,256,65535};
  for(j=0;j<sizeof(cases)/sizeof(cases[0]);j++){header(cases[j]);echo(cases[j]);}
  assert(!ferror(stderr));puts("MATRIX primary=14");
 } else if(strcmp(argv[1],"readonly")==0) {
  static const Icmpv6Header h={128,7,HTONS(0x1234)};
  static const Icmpv6EchoMessage e={129,0,HTONS(0xABCD),HTONS(0x0102),HTONS(0xFEDC)};
  icmpv6DumpMessage(&h);icmpv6DumpEchoMessage(&e);assert(!ferror(stderr));puts("READONLY primary=2");
 } else if(strcmp(argv[1],"error")==0) {
  assert(freopen("/dev/full","w",stderr)!=NULL);assert(setvbuf(stderr,NULL,_IONBF,0)==0);
  header(0);echo(0);assert(ferror(stderr));puts("ERROR primary=2 observed_stdio_error=1");
 } else if(strcmp(argv[1],"false-message")==0) {
  header(0);assert(!"FALSE_MESSAGE");
 } else if(strcmp(argv[1],"false-echo")==0) {
  echo(0);assert(!"FALSE_ECHO");
 } else return 2;
 return 0;
}
