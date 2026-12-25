#include "snmp/snmp_agent_usm.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 for(unsigned i=0; i<SNMP_AGENT_MAX_USERS; ++i) context.userTable[i].status = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 snmpCreateUserEntry(&context);
 snmpCreateUserEntry(NULL);
 for(unsigned i=0; i<SNMP_AGENT_MAX_USERS; ++i) context.userTable[i].status = MIB_ROW_STATUS_ACTIVE;
 SnmpUserEntry *full = snmpCreateUserEntry(&context);
 /*@ assert full_table: full == \null; */
 context.userTable[SNMP_AGENT_MAX_USERS-1].status = MIB_ROW_STATUS_NOT_READY;
 SnmpUserEntry *reuse = snmpCreateUserEntry(&context);
 /*@ assert last_reuse: reuse == &context.userTable[SNMP_AGENT_MAX_USERS-1]; */
 for(unsigned i=0; i<SNMP_AGENT_MAX_USERS; ++i) context.userTable[i].status = MIB_ROW_STATUS_NOT_READY;
 context.userTable[SNMP_AGENT_MAX_USERS-1].status = MIB_ROW_STATUS_UNUSED;
 SnmpUserEntry *priority = snmpCreateUserEntry(&context);
 /*@ assert unused_priority: priority == &context.userTable[SNMP_AGENT_MAX_USERS-1]; */
 for(unsigned i=0; i<SNMP_AGENT_MAX_USERS; ++i) context.userTable[i].status = MIB_ROW_STATUS_UNUSED;
 SnmpUserEntry *first = snmpCreateUserEntry(&context);
 /*@ assert first_unused: first == &context.userTable[0]; */
 /*@ assert untouched_payload: !\initialized(&context.response.buffer[0]); */
}
