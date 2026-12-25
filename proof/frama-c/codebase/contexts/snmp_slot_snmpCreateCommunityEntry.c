#include "snmp/snmp_agent_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 for(unsigned i=0; i<SNMP_AGENT_MAX_COMMUNITIES; ++i) context.communityTable[i].status = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 snmpCreateCommunityEntry(&context);
 snmpCreateCommunityEntry(NULL);
 for(unsigned i=0; i<SNMP_AGENT_MAX_COMMUNITIES; ++i) context.communityTable[i].status = MIB_ROW_STATUS_ACTIVE;
 SnmpUserEntry *full = snmpCreateCommunityEntry(&context);
 /*@ assert full_table: full == \null; */
 context.communityTable[SNMP_AGENT_MAX_COMMUNITIES-1].status = MIB_ROW_STATUS_NOT_READY;
 SnmpUserEntry *reuse = snmpCreateCommunityEntry(&context);
 /*@ assert last_reuse: reuse == &context.communityTable[SNMP_AGENT_MAX_COMMUNITIES-1]; */
 for(unsigned i=0; i<SNMP_AGENT_MAX_COMMUNITIES; ++i) context.communityTable[i].status = MIB_ROW_STATUS_NOT_READY;
 context.communityTable[SNMP_AGENT_MAX_COMMUNITIES-1].status = MIB_ROW_STATUS_UNUSED;
 SnmpUserEntry *priority = snmpCreateCommunityEntry(&context);
 /*@ assert unused_priority: priority == &context.communityTable[SNMP_AGENT_MAX_COMMUNITIES-1]; */
 for(unsigned i=0; i<SNMP_AGENT_MAX_COMMUNITIES; ++i) context.communityTable[i].status = MIB_ROW_STATUS_UNUSED;
 SnmpUserEntry *first = snmpCreateCommunityEntry(&context);
 /*@ assert first_unused: first == &context.communityTable[0]; */
 /*@ assert untouched_payload: !\initialized(&context.response.buffer[0]); */
}
