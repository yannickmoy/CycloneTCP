#include "mibs/ip_mib_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(IPV6_SUPPORT==DISABLED,"Reviewed disabled profile");
void proofEvaGeneratedEntry(void) {
 size_t n=(size_t)Frama_C_unsigned_long_long_interval(0,UINT64_MAX);int c=Frama_C_interval(INT32_MIN,INT32_MAX);
 error_t e=ipMibSetIpv6RouterAdvertSpinLock(NULL,NULL,n,NULL,n,c);
 /*@ assert unavailable: e==ERROR_WRITE_FAILED; */
 MibVariant value;e=ipMibSetIpv6RouterAdvertSpinLock(NULL,NULL,0,&value,SIZE_MAX,c);
 /*@ assert no_read: e==ERROR_WRITE_FAILED && !\initialized(value.octetString+0); */
}
