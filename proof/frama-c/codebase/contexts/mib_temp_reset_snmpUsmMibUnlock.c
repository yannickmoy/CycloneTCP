#include "mibs/snmp_usm_mib_impl.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void){
 SnmpAgentContext context;
 char pattern=(char)Frama_C_interval(CHAR_MIN,CHAR_MAX);
 int32_t marker=Frama_C_interval(INT32_MIN,INT32_MAX);
 snmpUsmMibBase.usmUserSpinLock=marker;
 snmpUsmMibBase.context=&context;
 snmpUsmMibUnlock();
 /*@ assert initialized_0_tempUser: \initialized((char *)&snmpUsmMibBase.tempUser+(0..sizeof(snmpUsmMibBase.tempUser)-1)); */
 /*@ assert zero_0_tempUser: \forall integer j;0<=j<sizeof(snmpUsmMibBase.tempUser) ==> ((char *)&snmpUsmMibBase.tempUser)[j]==0; */
 /*@ assert context_0: snmpUsmMibBase.context==&context; */
 /*@ assert counter_0: snmpUsmMibBase.usmUserSpinLock==marker; */
 osMemset(&snmpUsmMibBase.tempUser,pattern,sizeof(snmpUsmMibBase.tempUser));
 snmpUsmMibBase.context=NULL;
 snmpUsmMibUnlock();
 /*@ assert initialized_1_tempUser: \initialized((char *)&snmpUsmMibBase.tempUser+(0..sizeof(snmpUsmMibBase.tempUser)-1)); */
 /*@ assert zero_1_tempUser: \forall integer j;0<=j<sizeof(snmpUsmMibBase.tempUser) ==> ((char *)&snmpUsmMibBase.tempUser)[j]==0; */
 /*@ assert context_1: snmpUsmMibBase.context==\null; */
 /*@ assert counter_1: snmpUsmMibBase.usmUserSpinLock==marker; */
 snmpUsmMibBase.context=&context;
 snmpUsmMibUnlock();
 /*@ assert initialized_2_tempUser: \initialized((char *)&snmpUsmMibBase.tempUser+(0..sizeof(snmpUsmMibBase.tempUser)-1)); */
 /*@ assert zero_2_tempUser: \forall integer j;0<=j<sizeof(snmpUsmMibBase.tempUser) ==> ((char *)&snmpUsmMibBase.tempUser)[j]==0; */
 /*@ assert context_2: snmpUsmMibBase.context==&context; */
 /*@ assert counter_2: snmpUsmMibBase.usmUserSpinLock==marker; */
}
