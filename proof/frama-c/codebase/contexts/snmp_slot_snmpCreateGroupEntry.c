#include "snmp/snmp_agent_vacm.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 for(unsigned i=0; i<SNMP_AGENT_GROUP_TABLE_SIZE; ++i) context.groupTable[i].status = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 snmpCreateGroupEntry(&context);
 for(unsigned i=0; i<SNMP_AGENT_GROUP_TABLE_SIZE; ++i) context.groupTable[i].status = MIB_ROW_STATUS_ACTIVE;
 SnmpGroupEntry *full = snmpCreateGroupEntry(&context);
 /*@ assert full_table: full == \null; */
 context.groupTable[SNMP_AGENT_GROUP_TABLE_SIZE-1].status = MIB_ROW_STATUS_NOT_READY;
 SnmpGroupEntry *reuse = snmpCreateGroupEntry(&context);
 /*@ assert last_reuse: reuse == &context.groupTable[SNMP_AGENT_GROUP_TABLE_SIZE-1]; */
 for(unsigned i=0; i<SNMP_AGENT_GROUP_TABLE_SIZE; ++i) context.groupTable[i].status = MIB_ROW_STATUS_NOT_READY;
 context.groupTable[SNMP_AGENT_GROUP_TABLE_SIZE-1].status = MIB_ROW_STATUS_UNUSED;
 SnmpGroupEntry *priority = snmpCreateGroupEntry(&context);
 /*@ assert unused_priority: priority == &context.groupTable[SNMP_AGENT_GROUP_TABLE_SIZE-1]; */
 for(unsigned i=0; i<SNMP_AGENT_GROUP_TABLE_SIZE; ++i) context.groupTable[i].status = MIB_ROW_STATUS_UNUSED;
 SnmpGroupEntry *first = snmpCreateGroupEntry(&context);
 /*@ assert first_unused: first == &context.groupTable[0]; */
 /*@ assert untouched_payload: !\initialized(&context.response.buffer[0]); */
}
