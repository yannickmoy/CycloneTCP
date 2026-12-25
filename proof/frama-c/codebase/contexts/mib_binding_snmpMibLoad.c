#include "mibs/snmp_mib_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(_Alignof(SnmpMibBase) >= _Alignof(SnmpAgentContext), "Aligned self-reference control");
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 uint32_t saved=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 snmpMibBase.snmpGroup.snmpInPkts=saved;
 error_t error=snmpMibLoad(NULL);
 /*@ assert null_result: error == NO_ERROR; */
 /*@ assert null_stored: snmpMibBase.context == \null; */
 /*@ assert slot_initialized: \initialized(&snmpMibBase.context); */
 error=snmpMibLoad(&context);
 /*@ assert object_stored: error == NO_ERROR && snmpMibBase.context == &context; */
 /*@ assert payload_unwritten: !\initialized((unsigned char *)&context); */
 error=snmpMibLoad(&context+1);
 /*@ assert one_past_stored: error == NO_ERROR && snmpMibBase.context == &context+1; */
 error=snmpMibLoad(&snmpMibBase);
 /*@ assert self_reference: error == NO_ERROR && snmpMibBase.context == (SnmpAgentContext *)&snmpMibBase; */
 error=snmpMibLoad(snmpMibBase.context);
 /*@ assert existing_pointer_stored: error == NO_ERROR && snmpMibBase.context == (SnmpAgentContext *)&snmpMibBase; */
 /*@ assert metadata_preserved: snmpMibBase.snmpGroup.snmpInPkts == saved; */
}
