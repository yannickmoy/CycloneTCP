#include "mibs/snmp_framework_mib_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(_Alignof(SnmpFrameworkMibBase) >= _Alignof(SnmpAgentContext), "Aligned self-reference control");
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 error_t error=snmpFrameworkMibLoad(NULL);
 /*@ assert null_result: error == NO_ERROR; */
 /*@ assert null_stored: snmpFrameworkMibBase.context == \null; */
 /*@ assert slot_initialized: \initialized(&snmpFrameworkMibBase.context); */
 error=snmpFrameworkMibLoad(&context);
 /*@ assert object_stored: error == NO_ERROR && snmpFrameworkMibBase.context == &context; */
 /*@ assert payload_unwritten: !\initialized((unsigned char *)&context); */
 error=snmpFrameworkMibLoad(&context+1);
 /*@ assert one_past_stored: error == NO_ERROR && snmpFrameworkMibBase.context == &context+1; */
 error=snmpFrameworkMibLoad(&snmpFrameworkMibBase);
 /*@ assert self_reference: error == NO_ERROR && snmpFrameworkMibBase.context == (SnmpAgentContext *)&snmpFrameworkMibBase; */
 error=snmpFrameworkMibLoad(snmpFrameworkMibBase.context);
 /*@ assert existing_pointer_stored: error == NO_ERROR && snmpFrameworkMibBase.context == (SnmpAgentContext *)&snmpFrameworkMibBase; */
}
