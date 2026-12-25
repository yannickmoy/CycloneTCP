#include "proof/frama-c/models/common_helpers.h"
#include "snmp/snmp_agent.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 int32_t output;
#if (SNMP_V3_SUPPORT == ENABLED)
 context.engineBoots = Frama_C_interval(INT32_MIN, INT32_MAX);
 snmpAgentGetEngineBoots(&context, &output);
 snmpAgentGetEngineBoots(&context, &context.engineBoots);
 snmpAgentGetEngineBoots(&context, &context.engineTime);
#endif
 snmpAgentGetEngineBoots(&context, NULL);
 snmpAgentGetEngineBoots(NULL, &output);
 snmpAgentGetEngineBoots(NULL, NULL);
 snmpAgentGetEngineBoots(&context+1, NULL);
 snmpAgentGetEngineBoots(NULL, &output+1);
 /*@ assert untouched_payload: !\initialized(&context.response.buffer[0]); */
 /*@ assert untouched_mutex: !\initialized(&context.mutex); */
}
