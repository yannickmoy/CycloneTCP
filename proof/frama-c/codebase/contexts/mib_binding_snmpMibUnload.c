#include "mibs/snmp_mib_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(_Alignof(SnmpMibBase) >= _Alignof(SnmpAgentContext), "Aligned self-reference control");
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 uint32_t saved=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 snmpMibBase.snmpGroup.snmpInPkts=saved;
 snmpMibBase.context=&context;
 snmpMibUnload(NULL);
 /*@ assert live_pointer_cleared: snmpMibBase.context == \null; */
 /*@ assert slot_initialized: \initialized(&snmpMibBase.context); */
 snmpMibBase.context=&context+1;
 snmpMibUnload(&context+1);
 /*@ assert one_past_cleared: snmpMibBase.context == \null; */
 /*@ assert payload_unwritten: !\initialized((unsigned char *)&context); */
 snmpMibBase.context=(SnmpAgentContext *)&snmpMibBase;
 snmpMibUnload(&snmpMibBase);
 /*@ assert self_reference_cleared: snmpMibBase.context == \null; */
 snmpMibUnload(NULL);
 /*@ assert already_null_cleared: snmpMibBase.context == \null; */
 /*@ assert metadata_preserved: snmpMibBase.snmpGroup.snmpInPkts == saved; */
}
