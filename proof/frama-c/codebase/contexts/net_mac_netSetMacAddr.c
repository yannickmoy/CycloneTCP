#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <stdlib.h>
void proofEvaGeneratedEntry(void) {
 NetContext ctx;NetInterface iface,unused;MacAddr source,unwritten;error_t e;
 e=netSetMacAddr(NULL,&unwritten);
 /*@ assert unused_source: e==ERROR_INVALID_PARAMETER && !\initialized(&unwritten.b[0]); */
 e=netSetMacAddr(&unused,NULL);
 /*@ assert unused_interface: e==ERROR_INVALID_PARAMETER && !\initialized(&unused.netContext); */
 for(unsigned k=0;k<6;k++)source.b[k]=(uint8_t)Frama_C_interval(0,255);
 iface.netContext=&ctx;iface.id=42;
 e=netSetMacAddr(&iface,&source);
 /*@ assert ordinary_status: e==NO_ERROR; */
 /*@ assert copy: \forall integer k;0<=k<6 ==> iface.macAddr.b[k]==source.b[k]; */
 /*@ assert conversion: iface.eui64.b[0]==(source.b[0]^2) && iface.eui64.b[1]==source.b[1] && iface.eui64.b[2]==source.b[2] && iface.eui64.b[3]==255 && iface.eui64.b[4]==254 && iface.eui64.b[5]==source.b[3] && iface.eui64.b[6]==source.b[4] && iface.eui64.b[7]==source.b[5]; */
 /*@ assert frame: iface.id==42 && !\initialized(&ctx.mutex); */
 e=netSetMacAddr(&iface,&iface.macAddr);
 /*@ assert self: e==NO_ERROR && iface.eui64.b[0]==(source.b[0]^2); */
}
