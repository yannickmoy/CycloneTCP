#include "snmp/snmp_agent_pdu.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 char username[SNMP_MAX_USER_NAME_LEN + 1];
 const error_t errors[] = {ERROR_UNSUPPORTED_SECURITY_LEVEL, ERROR_NOT_IN_TIME_WINDOW,
 ERROR_UNKNOWN_USER_NAME, ERROR_UNKNOWN_ENGINE_ID, ERROR_AUTHENTICATION_FAILED,
 ERROR_DECRYPTION_FAILED, ERROR_UNAVAILABLE_CONTEXT, ERROR_UNKNOWN_CONTEXT, NO_ERROR};
 context.request.version = Frama_C_interval(INT32_MIN, INT32_MAX);
 context.request.msgId = Frama_C_interval(INT32_MIN, INT32_MAX);
 context.request.requestId = Frama_C_interval(INT32_MIN, INT32_MAX);
 context.engineBoots = Frama_C_interval(INT32_MIN, INT32_MAX);
 context.engineTime = Frama_C_interval(INT32_MIN, INT32_MAX);
 context.contextEngineLen = Frama_C_interval(0, sizeof(context.contextEngine));
 for (size_t i=0;i<sizeof(context.contextName)-1;i++)
   context.contextName[i] = Frama_C_interval(0, 255);
 context.contextName[sizeof(context.contextName)-1] = 0;
 for (size_t i=0;i<sizeof(username);i++) username[i] = Frama_C_interval(0,255);
 context.request.msgFlags = Frama_C_interval(0, 255);
 context.request.msgUserName = username;
 context.request.msgUserNameLen = Frama_C_interval(0, SNMP_MAX_USER_NAME_LEN);
 context.request.msgAuthParametersLen = Frama_C_interval(0, 64);
 context.request.msgPrivParametersLen = Frama_C_interval(0, sizeof(context.privParameters));
 snmpFormatReportPdu(&context, errors[Frama_C_interval(0,8)]);
}
