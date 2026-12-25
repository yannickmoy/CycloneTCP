#include "snmp/snmp_agent_message.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 char storage[2];
 const char *pointer = Frama_C_interval(0,2)==0 ? NULL : storage+Frama_C_interval(0,2);
 context.request.version = Frama_C_interval(INT32_MIN,INT32_MAX);
#if (SNMP_V1_SUPPORT == ENABLED || SNMP_V2C_SUPPORT == ENABLED)
 context.request.community = pointer;
 context.request.communityLen = Frama_C_size_t_interval(0,SIZE_MAX);
#endif
#if (SNMP_V3_SUPPORT == ENABLED)
 context.request.msgId = Frama_C_interval(INT32_MIN,INT32_MAX);
 context.request.msgFlags = Frama_C_interval(0,255);
 context.request.msgSecurityModel = Frama_C_interval(INT32_MIN,INT32_MAX);
 context.contextEngineLen = Frama_C_size_t_interval(0,SIZE_MAX);
 context.engineBoots = Frama_C_interval(INT32_MIN,INT32_MAX);
 context.engineTime = Frama_C_interval(INT32_MIN,INT32_MAX);
 context.request.msgUserName = pointer;
 context.request.msgUserNameLen = Frama_C_size_t_interval(0,SIZE_MAX);
 context.request.msgAuthParametersLen = Frama_C_size_t_interval(0,SIZE_MAX);
 context.request.msgPrivParametersLen = Frama_C_size_t_interval(0,SIZE_MAX);
 context.request.contextName = pointer;
 context.request.contextNameLen = Frama_C_size_t_interval(0,SIZE_MAX);
#endif
 context.request.requestId = Frama_C_interval(INT32_MIN,INT32_MAX);
#if (SNMP_V1_SUPPORT == ENABLED)
 context.response.enterpriseOidLen = Frama_C_size_t_interval(0,SIZE_MAX);
#endif
 snmpInitResponse(&context);
 /*@ assert untouched_payload: !\initialized(&context.response.buffer[0]); */
 /*@ assert untouched_buffer_length: !\initialized(&context.response.bufferLen); */
}
