#include "mibs/ip_mib_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(IPV6_SUPPORT==DISABLED,"Reviewed disabled profile");
void proofEvaGeneratedEntry(void) {
 size_t n=(size_t)Frama_C_unsigned_long_long_interval(0,UINT64_MAX);
 error_t e=ipMibGetIpv6RouterAdvertSpinLock(NULL,NULL,n,NULL,NULL);
 /*@ assert unavailable: e==ERROR_OBJECT_NOT_FOUND; */
 MibVariant value;size_t length;e=ipMibGetIpv6RouterAdvertSpinLock(NULL,NULL,0,&value,&length);
 /*@ assert no_write: e==ERROR_OBJECT_NOT_FOUND && !\initialized(value.octetString+0) && !\initialized(&length); */
}
