#include "mibs/snmp_community_mib_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(_Alignof(SnmpCommunityMibBase) >= _Alignof(SnmpAgentContext), "Aligned self-reference control");
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 uint32_t saved=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 snmpCommunityMibBase.tempCommunity.status=saved;
 snmpCommunityMibBase.context=&context;
 snmpCommunityMibUnload(NULL);
 /*@ assert live_pointer_cleared: snmpCommunityMibBase.context == \null; */
 /*@ assert slot_initialized: \initialized(&snmpCommunityMibBase.context); */
 snmpCommunityMibBase.context=&context+1;
 snmpCommunityMibUnload(&context+1);
 /*@ assert one_past_cleared: snmpCommunityMibBase.context == \null; */
 /*@ assert payload_unwritten: !\initialized((unsigned char *)&context); */
 snmpCommunityMibBase.context=(SnmpAgentContext *)&snmpCommunityMibBase;
 snmpCommunityMibUnload(&snmpCommunityMibBase);
 /*@ assert self_reference_cleared: snmpCommunityMibBase.context == \null; */
 snmpCommunityMibUnload(NULL);
 /*@ assert already_null_cleared: snmpCommunityMibBase.context == \null; */
 /*@ assert metadata_preserved: snmpCommunityMibBase.tempCommunity.status == saved; */
}
