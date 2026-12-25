#include "snmp/snmp_agent_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 SnmpMessage message;
 message.version = Frama_C_interval(INT32_MIN, INT32_MAX);
 error_t status = Frama_C_interval(INT32_MIN, INT32_MAX);
 uint_t index = Frama_C_unsigned_long_long_interval(0, UINT_MAX);
#if (MIB2_SUPPORT == ENABLED && MIB2_SNMP_GROUP_SUPPORT == ENABLED)
 mib2Base.snmpGroup.snmpOutTooBigs = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 mib2Base.snmpGroup.snmpOutNoSuchNames = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 mib2Base.snmpGroup.snmpOutBadValues = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
 mib2Base.snmpGroup.snmpOutGenErrs = Frama_C_unsigned_long_long_interval(0, UINT32_MAX);
#endif
 if(status < NO_ERROR) { snmpTranslateStatusCode(&message, status, index); }
 else if(status == NO_ERROR) { snmpTranslateStatusCode(&message, status, index); }
 else if(status < ERROR_WRONG_LENGTH) { snmpTranslateStatusCode(&message, status, index); }
 else if(status == ERROR_WRONG_LENGTH) { snmpTranslateStatusCode(&message, status, index); }
 else if(status == ERROR_WRONG_TYPE) { snmpTranslateStatusCode(&message, status, index); }
 else if(status == ERROR_WRONG_ENCODING) { snmpTranslateStatusCode(&message, status, index); }
 else if(status == ERROR_WRONG_VALUE) { snmpTranslateStatusCode(&message, status, index); }
 else if(status == ERROR_INCONSISTENT_VALUE) { snmpTranslateStatusCode(&message, status, index); }
 else if(status < ERROR_BUFFER_OVERFLOW) { snmpTranslateStatusCode(&message, status, index); }
 else if(status == ERROR_BUFFER_OVERFLOW) { snmpTranslateStatusCode(&message, status, index); }
 else if(status < ERROR_ACCESS_DENIED) { snmpTranslateStatusCode(&message, status, index); }
 else if(status == ERROR_ACCESS_DENIED) { snmpTranslateStatusCode(&message, status, index); }
 else if(status == ERROR_NOT_WRITABLE) { snmpTranslateStatusCode(&message, status, index); }
 else if(status < ERROR_WRITE_FAILED) { snmpTranslateStatusCode(&message, status, index); }
 else if(status == ERROR_WRITE_FAILED) { snmpTranslateStatusCode(&message, status, index); }
 else if(status == ERROR_READ_FAILED) { snmpTranslateStatusCode(&message, status, index); }
 else if(status < ERROR_OBJECT_NOT_FOUND) { snmpTranslateStatusCode(&message, status, index); }
 else if(status == ERROR_OBJECT_NOT_FOUND) { snmpTranslateStatusCode(&message, status, index); }
 else if(status == ERROR_INSTANCE_NOT_FOUND) { snmpTranslateStatusCode(&message, status, index); }
 else if(status < ERROR_AUTHORIZATION_FAILED) { snmpTranslateStatusCode(&message, status, index); }
 else if(status == ERROR_AUTHORIZATION_FAILED) { snmpTranslateStatusCode(&message, status, index); }
 else { snmpTranslateStatusCode(&message, status, index); }
 /*@ assert untouched_payload: !\initialized(&message.buffer[0]); */
 /*@ assert untouched_buffer_length: !\initialized(&message.bufferLen); */
}
