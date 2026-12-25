#include "mibs/snmp_framework_mib_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(_Alignof(SnmpFrameworkMibBase) >= _Alignof(SnmpAgentContext), "Aligned self-reference control");
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 snmpFrameworkMibBase.context=&context;
 snmpFrameworkMibUnload(NULL);
 /*@ assert live_pointer_cleared: snmpFrameworkMibBase.context == \null; */
 /*@ assert slot_initialized: \initialized(&snmpFrameworkMibBase.context); */
 snmpFrameworkMibBase.context=&context+1;
 snmpFrameworkMibUnload(&context+1);
 /*@ assert one_past_cleared: snmpFrameworkMibBase.context == \null; */
 /*@ assert payload_unwritten: !\initialized((unsigned char *)&context); */
 snmpFrameworkMibBase.context=(SnmpAgentContext *)&snmpFrameworkMibBase;
 snmpFrameworkMibUnload(&snmpFrameworkMibBase);
 /*@ assert self_reference_cleared: snmpFrameworkMibBase.context == \null; */
 snmpFrameworkMibUnload(NULL);
 /*@ assert already_null_cleared: snmpFrameworkMibBase.context == \null; */
}
