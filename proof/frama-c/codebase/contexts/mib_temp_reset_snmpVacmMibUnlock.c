#include "mibs/snmp_vacm_mib_impl.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void){
 SnmpAgentContext context;
 char pattern=(char)Frama_C_interval(CHAR_MIN,CHAR_MAX);
 int32_t marker=Frama_C_interval(INT32_MIN,INT32_MAX);
 snmpVacmMibBase.vacmViewSpinLock=marker;
 snmpVacmMibBase.context=&context;
 snmpVacmMibUnlock();
 /*@ assert initialized_0_tempGroupEntry: \initialized((char *)&snmpVacmMibBase.tempGroupEntry+(0..sizeof(snmpVacmMibBase.tempGroupEntry)-1)); */
 /*@ assert zero_0_tempGroupEntry: \forall integer j;0<=j<sizeof(snmpVacmMibBase.tempGroupEntry) ==> ((char *)&snmpVacmMibBase.tempGroupEntry)[j]==0; */
 /*@ assert initialized_0_tempAccessEntry: \initialized((char *)&snmpVacmMibBase.tempAccessEntry+(0..sizeof(snmpVacmMibBase.tempAccessEntry)-1)); */
 /*@ assert zero_0_tempAccessEntry: \forall integer j;0<=j<sizeof(snmpVacmMibBase.tempAccessEntry) ==> ((char *)&snmpVacmMibBase.tempAccessEntry)[j]==0; */
 /*@ assert initialized_0_tempViewEntry: \initialized((char *)&snmpVacmMibBase.tempViewEntry+(0..sizeof(snmpVacmMibBase.tempViewEntry)-1)); */
 /*@ assert zero_0_tempViewEntry: \forall integer j;0<=j<sizeof(snmpVacmMibBase.tempViewEntry) ==> ((char *)&snmpVacmMibBase.tempViewEntry)[j]==0; */
 /*@ assert context_0: snmpVacmMibBase.context==&context; */
 /*@ assert counter_0: snmpVacmMibBase.vacmViewSpinLock==marker; */
 osMemset(&snmpVacmMibBase.tempGroupEntry,pattern,sizeof(snmpVacmMibBase.tempGroupEntry));
 osMemset(&snmpVacmMibBase.tempAccessEntry,pattern,sizeof(snmpVacmMibBase.tempAccessEntry));
 osMemset(&snmpVacmMibBase.tempViewEntry,pattern,sizeof(snmpVacmMibBase.tempViewEntry));
 snmpVacmMibBase.context=NULL;
 snmpVacmMibUnlock();
 /*@ assert initialized_1_tempGroupEntry: \initialized((char *)&snmpVacmMibBase.tempGroupEntry+(0..sizeof(snmpVacmMibBase.tempGroupEntry)-1)); */
 /*@ assert zero_1_tempGroupEntry: \forall integer j;0<=j<sizeof(snmpVacmMibBase.tempGroupEntry) ==> ((char *)&snmpVacmMibBase.tempGroupEntry)[j]==0; */
 /*@ assert initialized_1_tempAccessEntry: \initialized((char *)&snmpVacmMibBase.tempAccessEntry+(0..sizeof(snmpVacmMibBase.tempAccessEntry)-1)); */
 /*@ assert zero_1_tempAccessEntry: \forall integer j;0<=j<sizeof(snmpVacmMibBase.tempAccessEntry) ==> ((char *)&snmpVacmMibBase.tempAccessEntry)[j]==0; */
 /*@ assert initialized_1_tempViewEntry: \initialized((char *)&snmpVacmMibBase.tempViewEntry+(0..sizeof(snmpVacmMibBase.tempViewEntry)-1)); */
 /*@ assert zero_1_tempViewEntry: \forall integer j;0<=j<sizeof(snmpVacmMibBase.tempViewEntry) ==> ((char *)&snmpVacmMibBase.tempViewEntry)[j]==0; */
 /*@ assert context_1: snmpVacmMibBase.context==\null; */
 /*@ assert counter_1: snmpVacmMibBase.vacmViewSpinLock==marker; */
 snmpVacmMibBase.context=&context;
 snmpVacmMibUnlock();
 /*@ assert initialized_2_tempGroupEntry: \initialized((char *)&snmpVacmMibBase.tempGroupEntry+(0..sizeof(snmpVacmMibBase.tempGroupEntry)-1)); */
 /*@ assert zero_2_tempGroupEntry: \forall integer j;0<=j<sizeof(snmpVacmMibBase.tempGroupEntry) ==> ((char *)&snmpVacmMibBase.tempGroupEntry)[j]==0; */
 /*@ assert initialized_2_tempAccessEntry: \initialized((char *)&snmpVacmMibBase.tempAccessEntry+(0..sizeof(snmpVacmMibBase.tempAccessEntry)-1)); */
 /*@ assert zero_2_tempAccessEntry: \forall integer j;0<=j<sizeof(snmpVacmMibBase.tempAccessEntry) ==> ((char *)&snmpVacmMibBase.tempAccessEntry)[j]==0; */
 /*@ assert initialized_2_tempViewEntry: \initialized((char *)&snmpVacmMibBase.tempViewEntry+(0..sizeof(snmpVacmMibBase.tempViewEntry)-1)); */
 /*@ assert zero_2_tempViewEntry: \forall integer j;0<=j<sizeof(snmpVacmMibBase.tempViewEntry) ==> ((char *)&snmpVacmMibBase.tempViewEntry)[j]==0; */
 /*@ assert context_2: snmpVacmMibBase.context==&context; */
 /*@ assert counter_2: snmpVacmMibBase.vacmViewSpinLock==marker; */
}
