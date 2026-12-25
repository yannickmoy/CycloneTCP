#include "snmp/snmp_agent_message.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
   SnmpMessage message;
   message.version=Frama_C_interval(INT32_MIN,INT32_MAX);
#if (SNMP_V1_SUPPORT == ENABLED || SNMP_V2C_SUPPORT == ENABLED)
   message.communityLen=Frama_C_size_t_interval(0,SIZE_MAX);
#endif
#if (SNMP_V1_SUPPORT == ENABLED)
   message.enterpriseOidLen=Frama_C_size_t_interval(0,SIZE_MAX);
#endif
#if (SNMP_V3_SUPPORT == ENABLED)
   message.msgAuthEngineIdLen=Frama_C_size_t_interval(0,SIZE_MAX);
   message.msgUserNameLen=Frama_C_size_t_interval(0,SIZE_MAX);
   message.msgAuthParametersLen=Frama_C_size_t_interval(0,SIZE_MAX);
   message.msgPrivParametersLen=Frama_C_size_t_interval(0,SIZE_MAX);
   message.contextEngineIdLen=Frama_C_size_t_interval(0,SIZE_MAX);
   message.contextNameLen=Frama_C_size_t_interval(0,SIZE_MAX);
#endif
   snmpComputeMessageOverhead(&message);
   /*@ assert untouched_payload: !\initialized(&message.buffer[0]); */
   /*@ assert untouched_input_length: !\initialized(&message.bufferLen); */
}
