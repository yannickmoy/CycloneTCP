#include "mibs/snmp_usm_mib_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(_Alignof(SnmpUsmMibBase) >= _Alignof(SnmpAgentContext), "Aligned self-reference control");
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 int32_t saved=Frama_C_interval(INT_MIN,INT_MAX);
 snmpUsmMibBase.usmUserSpinLock=saved;
 snmpUsmMibBase.context=&context;
 snmpUsmMibUnload(NULL);
 /*@ assert live_pointer_cleared: snmpUsmMibBase.context == \null; */
 /*@ assert slot_initialized: \initialized(&snmpUsmMibBase.context); */
 snmpUsmMibBase.context=&context+1;
 snmpUsmMibUnload(&context+1);
 /*@ assert one_past_cleared: snmpUsmMibBase.context == \null; */
 /*@ assert payload_unwritten: !\initialized((unsigned char *)&context); */
 snmpUsmMibBase.context=(SnmpAgentContext *)&snmpUsmMibBase;
 snmpUsmMibUnload(&snmpUsmMibBase);
 /*@ assert self_reference_cleared: snmpUsmMibBase.context == \null; */
 snmpUsmMibUnload(NULL);
 /*@ assert already_null_cleared: snmpUsmMibBase.context == \null; */
 /*@ assert metadata_preserved: snmpUsmMibBase.usmUserSpinLock == saved; */
}
