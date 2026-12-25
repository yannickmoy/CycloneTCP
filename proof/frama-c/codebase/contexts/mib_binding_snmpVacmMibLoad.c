#include "mibs/snmp_vacm_mib_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(_Alignof(SnmpVacmMibBase) >= _Alignof(SnmpAgentContext), "Aligned self-reference control");
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 int32_t saved=Frama_C_interval(INT_MIN,INT_MAX);
 snmpVacmMibBase.vacmViewSpinLock=saved;
 error_t error=snmpVacmMibLoad(NULL);
 /*@ assert null_result: error == NO_ERROR; */
 /*@ assert null_stored: snmpVacmMibBase.context == \null; */
 /*@ assert slot_initialized: \initialized(&snmpVacmMibBase.context); */
 error=snmpVacmMibLoad(&context);
 /*@ assert object_stored: error == NO_ERROR && snmpVacmMibBase.context == &context; */
 /*@ assert payload_unwritten: !\initialized((unsigned char *)&context); */
 error=snmpVacmMibLoad(&context+1);
 /*@ assert one_past_stored: error == NO_ERROR && snmpVacmMibBase.context == &context+1; */
 error=snmpVacmMibLoad(&snmpVacmMibBase);
 /*@ assert self_reference: error == NO_ERROR && snmpVacmMibBase.context == (SnmpAgentContext *)&snmpVacmMibBase; */
 error=snmpVacmMibLoad(snmpVacmMibBase.context);
 /*@ assert existing_pointer_stored: error == NO_ERROR && snmpVacmMibBase.context == (SnmpAgentContext *)&snmpVacmMibBase; */
 /*@ assert metadata_preserved: snmpVacmMibBase.vacmViewSpinLock == saved; */
}
