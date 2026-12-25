#include "mibs/snmp_usm_mib_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(_Alignof(SnmpUsmMibBase) >= _Alignof(SnmpAgentContext), "Aligned self-reference control");
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 int32_t saved=Frama_C_interval(INT_MIN,INT_MAX);
 snmpUsmMibBase.usmUserSpinLock=saved;
 error_t error=snmpUsmMibLoad(NULL);
 /*@ assert null_result: error == NO_ERROR; */
 /*@ assert null_stored: snmpUsmMibBase.context == \null; */
 /*@ assert slot_initialized: \initialized(&snmpUsmMibBase.context); */
 error=snmpUsmMibLoad(&context);
 /*@ assert object_stored: error == NO_ERROR && snmpUsmMibBase.context == &context; */
 /*@ assert payload_unwritten: !\initialized((unsigned char *)&context); */
 error=snmpUsmMibLoad(&context+1);
 /*@ assert one_past_stored: error == NO_ERROR && snmpUsmMibBase.context == &context+1; */
 error=snmpUsmMibLoad(&snmpUsmMibBase);
 /*@ assert self_reference: error == NO_ERROR && snmpUsmMibBase.context == (SnmpAgentContext *)&snmpUsmMibBase; */
 error=snmpUsmMibLoad(snmpUsmMibBase.context);
 /*@ assert existing_pointer_stored: error == NO_ERROR && snmpUsmMibBase.context == (SnmpAgentContext *)&snmpUsmMibBase; */
 /*@ assert metadata_preserved: snmpUsmMibBase.usmUserSpinLock == saved; */
}
