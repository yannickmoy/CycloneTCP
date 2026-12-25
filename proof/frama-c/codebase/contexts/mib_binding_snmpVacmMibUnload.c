#include "mibs/snmp_vacm_mib_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(_Alignof(SnmpVacmMibBase) >= _Alignof(SnmpAgentContext), "Aligned self-reference control");
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 int32_t saved=Frama_C_interval(INT_MIN,INT_MAX);
 snmpVacmMibBase.vacmViewSpinLock=saved;
 snmpVacmMibBase.context=&context;
 snmpVacmMibUnload(NULL);
 /*@ assert live_pointer_cleared: snmpVacmMibBase.context == \null; */
 /*@ assert slot_initialized: \initialized(&snmpVacmMibBase.context); */
 snmpVacmMibBase.context=&context+1;
 snmpVacmMibUnload(&context+1);
 /*@ assert one_past_cleared: snmpVacmMibBase.context == \null; */
 /*@ assert payload_unwritten: !\initialized((unsigned char *)&context); */
 snmpVacmMibBase.context=(SnmpAgentContext *)&snmpVacmMibBase;
 snmpVacmMibUnload(&snmpVacmMibBase);
 /*@ assert self_reference_cleared: snmpVacmMibBase.context == \null; */
 snmpVacmMibUnload(NULL);
 /*@ assert already_null_cleared: snmpVacmMibBase.context == \null; */
 /*@ assert metadata_preserved: snmpVacmMibBase.vacmViewSpinLock == saved; */
}
