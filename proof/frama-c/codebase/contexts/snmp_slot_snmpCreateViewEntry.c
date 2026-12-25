#include "snmp/snmp_agent_vacm.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 for(unsigned i=0; i<SNMP_AGENT_VIEW_TABLE_SIZE; ++i) context.viewTable[i].status = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 snmpCreateViewEntry(&context);
 for(unsigned i=0; i<SNMP_AGENT_VIEW_TABLE_SIZE; ++i) context.viewTable[i].status = MIB_ROW_STATUS_ACTIVE;
 SnmpViewEntry *full = snmpCreateViewEntry(&context);
 /*@ assert full_table: full == \null; */
 context.viewTable[SNMP_AGENT_VIEW_TABLE_SIZE-1].status = MIB_ROW_STATUS_NOT_READY;
 SnmpViewEntry *reuse = snmpCreateViewEntry(&context);
 /*@ assert last_reuse: reuse == &context.viewTable[SNMP_AGENT_VIEW_TABLE_SIZE-1]; */
 for(unsigned i=0; i<SNMP_AGENT_VIEW_TABLE_SIZE; ++i) context.viewTable[i].status = MIB_ROW_STATUS_NOT_READY;
 context.viewTable[SNMP_AGENT_VIEW_TABLE_SIZE-1].status = MIB_ROW_STATUS_UNUSED;
 SnmpViewEntry *priority = snmpCreateViewEntry(&context);
 /*@ assert unused_priority: priority == &context.viewTable[SNMP_AGENT_VIEW_TABLE_SIZE-1]; */
 for(unsigned i=0; i<SNMP_AGENT_VIEW_TABLE_SIZE; ++i) context.viewTable[i].status = MIB_ROW_STATUS_UNUSED;
 SnmpViewEntry *first = snmpCreateViewEntry(&context);
 /*@ assert first_unused: first == &context.viewTable[0]; */
 /*@ assert untouched_payload: !\initialized(&context.response.buffer[0]); */
}
