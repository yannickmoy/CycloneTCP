#include "core/net.h"
#include "ipv4/ipv4.h"
void headerZero(void){Ipv4Header x={0};ipv4DumpHeader(&x);}
void headerMax(void){Ipv4Header x={.version=15,.headerLength=15,.typeOfService=255,.totalLength=65535,.identification=65535,.fragmentOffset=65535,.timeToLive=255,.protocol=255,.headerChecksum=65535,.srcAddr=0xFFFFFFFF,.destAddr=0xFFFFFFFF};ipv4DumpHeader(&x);}
void headerReadonly(void){static const Ipv4Header x={.version=4,.headerLength=5,.totalLength=HTONS(20),.srcAddr=IPV4_ADDR(1,2,3,4),.destAddr=IPV4_ADDR(5,6,7,8)};ipv4DumpHeader(&x);}
void headerUnusedTail(void){struct {Ipv4Header x;uint8_t tail[40];} p;p.x=(Ipv4Header){.version=4,.headerLength=15};ipv4DumpHeader(&p.x);}
void headerMalformedIhl(void){Ipv4Header x={.version=15,.headerLength=0};ipv4DumpHeader(&x);}
void missingHeaderNull(void){ipv4DumpHeader(NULL);}
void missingHeaderFirst(void){Ipv4Header x;x.typeOfService=0;x.totalLength=0;x.identification=0;x.fragmentOffset=0;x.timeToLive=0;x.protocol=0;x.headerChecksum=0;x.srcAddr=0;x.destAddr=0;ipv4DumpHeader(&x);}
void missingHeaderDestination(void){Ipv4Header x;x.version=4;x.headerLength=5;x.typeOfService=0;x.totalLength=0;x.identification=0;x.fragmentOffset=0;x.timeToLive=0;x.protocol=0;x.headerChecksum=0;x.srcAddr=0;ipv4DumpHeader(&x);}
void falseHeader(void){Ipv4Header x={0};ipv4DumpHeader(&x);/*@ assert negative_post: \false; */}
void formatterPrivate(void){char_t s[16];char_t *r=ipv4AddrToString(IPV4_ADDR(1,2,3,4),s);(void)r;/*@ assert private_result: r == s; */}
void formatterStatic(void){char_t *r=ipv4AddrToString(IPV4_ADDR(255,255,255,255),NULL);(void)r;/*@ assert nonnull_result: r != \null; */}
