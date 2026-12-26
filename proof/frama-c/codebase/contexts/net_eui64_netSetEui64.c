#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(Eui64)==8,"Reviewed EUI-64 layout");
void proofEvaGeneratedEntry(void) {
 NetContext context;NetInterface iface,unused,other;Eui64 source,unwritten;
 error_t e=netSetEui64(NULL,&unwritten);
 /*@ assert null_interface: e==ERROR_INVALID_PARAMETER && !\initialized(&unwritten.b[0]); */
 e=netSetEui64(&unused,NULL);
 /*@ assert null_source: e==ERROR_INVALID_PARAMETER && !\initialized(&unused.netContext); */
 e=netSetEui64(&unused+1,NULL);
 /*@ assert unused_one_past: e==ERROR_INVALID_PARAMETER; */
 iface.netContext=&context;iface.id=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint32_t marker=iface.id;unsigned k;
 /*@ loop invariant 0<=k<=8;
     loop invariant \initialized(source.b+(0..k-1));
     loop assigns k,source.b[0..7],Frama_C_entropy_source;
     loop variant 8-k;
 */
 for(k=0;k<8;k++)source.b[k]=(uint8_t)Frama_C_interval(0,255);
 e=netSetEui64(&iface,&source);
 /*@ assert copy_status: e==NO_ERROR; */
 /*@ assert copy_initialized: \initialized(&iface.eui64); */
 /*@ assert copy_bytes: \forall integer k;0<=k<8 ==> iface.eui64.b[k]==source.b[k]; */
 /*@ assert copy_frame: iface.id==marker && iface.netContext==&context && !\initialized(&context.mutex); */
 e=netSetEui64(&iface,&iface.eui64);
 /*@ assert self_status: e==NO_ERROR; */
 /*@ assert self_bytes: \forall integer k;0<=k<8 ==> iface.eui64.b[k]==source.b[k]; */
 /*@ assert self_frame: iface.id==marker && !\initialized(&context.mutex); */
 static const NetContext readonly_context;
 iface.netContext=(NetContext *)&readonly_context;other.eui64=source;
 e=netSetEui64(&iface,&other.eui64);
 /*@ assert readonly_context_status: e==NO_ERROR; */
 /*@ assert readonly_context_bytes: \forall integer k;0<=k<8 ==> iface.eui64.b[k]==source.b[k]; */
 /*@ assert other_metadata_unwritten: !\initialized(&other.netContext); */
}
