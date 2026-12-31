/* Finite real generic Error dump; no logging replacement. */
#include "core/net.h"
#include "ipv6/icmpv6.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
static void dump(unsigned k) {
 Icmpv6ErrorMessage m;
 m.type=(uint8_t)(4+k);m.code=(uint8_t)(2+k);m.checksum=htons((uint16_t)(0x1234+k));m.parameter=htonl((uint32_t)(0x01020304+k));
 icmpv6DumpErrorMessage(&m);
 assert(m.type==(uint8_t)(4+k) && m.code==(uint8_t)(2+k));
 assert(m.checksum==htons((uint16_t)(0x1234+k)) && m.parameter==htonl((uint32_t)(0x01020304+k)));
}
int main(int argc,char **argv) {
 unsigned j;assert(argc==2);
 if(strcmp(argv[1],"matrix")==0) {
  static const unsigned cases[]={0,1,7,127,255,256,65535};
  for(j=0;j<sizeof(cases)/sizeof(cases[0]);j++)dump(cases[j]);
  assert(!ferror(stderr));puts("MATRIX primary=7");
 } else if(strcmp(argv[1],"readonly")==0) {
  static const Icmpv6ErrorMessage m={4,2,HTONS(0x1234),HTONL(0x01020304)};
  icmpv6DumpErrorMessage(&m);assert(!ferror(stderr));puts("READONLY primary=1");
 } else if(strcmp(argv[1],"error")==0) {
  assert(freopen("/dev/full","w",stderr)!=NULL);assert(setvbuf(stderr,NULL,_IONBF,0)==0);
  dump(0);assert(ferror(stderr));puts("ERROR primary=1 observed_stdio_error=1");
 } else if(strcmp(argv[1],"false-error")==0) { dump(0);assert(!"FALSE_ERROR"); }
 else return 2;
 return 0;
}
