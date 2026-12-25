#include "mibs/snmp_vacm_mib_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(int32_t)==4 && sizeof(bool_t)==4,"Reviewed integer layouts");
void proofEvaGeneratedEntry(void) {
 MibVariant value;int32_t old=Frama_C_interval(INT32_MIN,INT32_MAX);
 int32_t supplied=Frama_C_interval(INT32_MIN,INT32_MAX);bool_t commit=Frama_C_interval(INT32_MIN,INT32_MAX);
 size_t ignored=(size_t)Frama_C_unsigned_long_long_interval(0,UINT64_MAX);
 snmpVacmMibBase.vacmViewSpinLock=old;value.integer=supplied;
 error_t error=snmpVacmMibSetViewSpinLock(NULL,NULL,ignored,&value,ignored,commit);
 /*@ assert status: error==(supplied==old ? NO_ERROR : ERROR_INCONSISTENT_VALUE); */
 /*@ assert unchanged: (!commit || supplied!=old) ==> snmpVacmMibBase.vacmViewSpinLock==old; */
 /*@ assert updated: (commit && supplied==old) ==> snmpVacmMibBase.vacmViewSpinLock==(old<0 || old==INT32_MAX ? 0 : old+1); */
 /*@ assert source_frame: value.integer==supplied; */
 /*@ assert initialized_counter: \initialized(&snmpVacmMibBase.vacmViewSpinLock); */
 /*@ assert unwritten_tail: !\initialized(value.octetString+4); */
 snmpVacmMibBase.vacmViewSpinLock=INT32_MAX;value.integer=INT32_MAX;
 error=snmpVacmMibSetViewSpinLock(NULL,NULL,0,&value,0,-1);
 /*@ assert maximum_wrap: error==NO_ERROR && snmpVacmMibBase.vacmViewSpinLock==0; */
 snmpVacmMibBase.vacmViewSpinLock=INT32_MIN;value.integer=INT32_MIN;
 error=snmpVacmMibSetViewSpinLock(NULL,NULL,SIZE_MAX,&value,SIZE_MAX,2);
 /*@ assert negative_normalized: error==NO_ERROR && snmpVacmMibBase.vacmViewSpinLock==0; */
 snmpVacmMibBase.vacmViewSpinLock=7;value.integer=8;
 error=snmpVacmMibSetViewSpinLock(NULL,NULL,SIZE_MAX,&value,0,1);
 /*@ assert mismatch: error==ERROR_INCONSISTENT_VALUE && snmpVacmMibBase.vacmViewSpinLock==7; */
 value.integer=7;error=snmpVacmMibSetViewSpinLock(NULL,NULL,0,&value,SIZE_MAX,0);
 /*@ assert dry_run: error==NO_ERROR && snmpVacmMibBase.vacmViewSpinLock==7; */
}
