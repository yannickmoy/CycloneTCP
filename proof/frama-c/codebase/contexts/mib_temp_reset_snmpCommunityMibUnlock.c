#include "mibs/snmp_community_mib_impl.c"
#include <__fc_builtin.h>
#include <limits.h>
void proofEvaGeneratedEntry(void){
 SnmpAgentContext context;
 char pattern=(char)Frama_C_interval(CHAR_MIN,CHAR_MAX);
 snmpCommunityMibBase.context=&context;
 snmpCommunityMibUnlock();
 /*@ assert initialized_0_tempCommunity: \initialized((char *)&snmpCommunityMibBase.tempCommunity+(0..sizeof(snmpCommunityMibBase.tempCommunity)-1)); */
 /*@ assert zero_0_tempCommunity: \forall integer j;0<=j<sizeof(snmpCommunityMibBase.tempCommunity) ==> ((char *)&snmpCommunityMibBase.tempCommunity)[j]==0; */
 /*@ assert context_0: snmpCommunityMibBase.context==&context; */
 osMemset(&snmpCommunityMibBase.tempCommunity,pattern,sizeof(snmpCommunityMibBase.tempCommunity));
 snmpCommunityMibBase.context=NULL;
 snmpCommunityMibUnlock();
 /*@ assert initialized_1_tempCommunity: \initialized((char *)&snmpCommunityMibBase.tempCommunity+(0..sizeof(snmpCommunityMibBase.tempCommunity)-1)); */
 /*@ assert zero_1_tempCommunity: \forall integer j;0<=j<sizeof(snmpCommunityMibBase.tempCommunity) ==> ((char *)&snmpCommunityMibBase.tempCommunity)[j]==0; */
 /*@ assert context_1: snmpCommunityMibBase.context==\null; */
 snmpCommunityMibBase.context=&context;
 snmpCommunityMibUnlock();
 /*@ assert initialized_2_tempCommunity: \initialized((char *)&snmpCommunityMibBase.tempCommunity+(0..sizeof(snmpCommunityMibBase.tempCommunity)-1)); */
 /*@ assert zero_2_tempCommunity: \forall integer j;0<=j<sizeof(snmpCommunityMibBase.tempCommunity) ==> ((char *)&snmpCommunityMibBase.tempCommunity)[j]==0; */
 /*@ assert context_2: snmpCommunityMibBase.context==&context; */
}
