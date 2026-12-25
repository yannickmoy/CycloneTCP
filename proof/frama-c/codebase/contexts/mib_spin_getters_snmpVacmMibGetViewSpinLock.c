#include "mibs/snmp_vacm_mib_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(SNMP_VACM_MIB_SUPPORT==ENABLED,"Reviewed enabled profile");
void proofEvaGeneratedEntry(void) {
 MibVariant value;int32_t old=Frama_C_interval(INT32_MIN,INT32_MAX);size_t ignored=(size_t)Frama_C_unsigned_long_long_interval(0,UINT64_MAX);
 snmpVacmMibBase.vacmViewSpinLock=old;error_t e=snmpVacmMibGetViewSpinLock(NULL,NULL,ignored,&value,NULL);
 /*@ assert copied: e==NO_ERROR && value.integer==old; */
 /*@ assert initialized: \initialized(&value.integer); */
 /*@ assert unwritten_tail: !\initialized(value.octetString+4); */
 /*@ assert global_frame: snmpVacmMibBase.vacmViewSpinLock==old; */
 size_t length;e=snmpVacmMibGetViewSpinLock(NULL,NULL,SIZE_MAX,&value,&length);
 /*@ assert length_unwritten: !\initialized(&length); */
 /*@ assert repeated: e==NO_ERROR && value.integer==old; */
 length=SIZE_MAX;e=snmpVacmMibGetViewSpinLock(NULL,NULL,0,&value,&length);
 /*@ assert length_unchanged: length==SIZE_MAX; */
}
