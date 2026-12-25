#include "snmp/snmp_agent_vacm.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 for(unsigned i=0; i<SNMP_AGENT_ACCESS_TABLE_SIZE; ++i) context.accessTable[i].status = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 snmpCreateAccessEntry(&context);
 for(unsigned i=0; i<SNMP_AGENT_ACCESS_TABLE_SIZE; ++i) context.accessTable[i].status = MIB_ROW_STATUS_ACTIVE;
 SnmpAccessEntry *full = snmpCreateAccessEntry(&context);
 /*@ assert full_table: full == \null; */
 context.accessTable[SNMP_AGENT_ACCESS_TABLE_SIZE-1].status = MIB_ROW_STATUS_NOT_READY;
 SnmpAccessEntry *reuse = snmpCreateAccessEntry(&context);
 /*@ assert last_reuse: reuse == &context.accessTable[SNMP_AGENT_ACCESS_TABLE_SIZE-1]; */
 for(unsigned i=0; i<SNMP_AGENT_ACCESS_TABLE_SIZE; ++i) context.accessTable[i].status = MIB_ROW_STATUS_NOT_READY;
 context.accessTable[SNMP_AGENT_ACCESS_TABLE_SIZE-1].status = MIB_ROW_STATUS_UNUSED;
 SnmpAccessEntry *priority = snmpCreateAccessEntry(&context);
 /*@ assert unused_priority: priority == &context.accessTable[SNMP_AGENT_ACCESS_TABLE_SIZE-1]; */
 for(unsigned i=0; i<SNMP_AGENT_ACCESS_TABLE_SIZE; ++i) context.accessTable[i].status = MIB_ROW_STATUS_UNUSED;
 SnmpAccessEntry *first = snmpCreateAccessEntry(&context);
 /*@ assert first_unused: first == &context.accessTable[0]; */
 /*@ assert untouched_payload: !\initialized(&context.response.buffer[0]); */
}
