#include "proof/frama-c/models/snmp_boot_clock.h"
#include "snmp/snmp_agent.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 int32_t value = Frama_C_interval(INT32_MIN, INT32_MAX);
 systemTicks = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 if(value < 0) {
  snmpAgentSetEngineBoots(&context, value);
 } else {
  snmpAgentSetEngineBoots(&context, value);
 }
 snmpAgentSetEngineBoots(NULL, value);
 int32_t negative = Frama_C_interval(INT32_MIN, -1);
 snmpAgentSetEngineBoots(&context+1, negative);
 /*@ assert untouched_payload: !\initialized(&context.response.buffer[0]); */
 /*@ assert untouched_mutex: !\initialized(&context.mutex); */
}
