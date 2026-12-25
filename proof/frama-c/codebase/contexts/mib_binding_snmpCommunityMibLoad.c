#include "mibs/snmp_community_mib_impl.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(_Alignof(SnmpCommunityMibBase) >= _Alignof(SnmpAgentContext), "Aligned self-reference control");
void proofEvaGeneratedEntry(void) {
 SnmpAgentContext context;
 uint32_t saved=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 snmpCommunityMibBase.tempCommunity.status=saved;
 error_t error=snmpCommunityMibLoad(NULL);
 /*@ assert null_result: error == NO_ERROR; */
 /*@ assert null_stored: snmpCommunityMibBase.context == \null; */
 /*@ assert slot_initialized: \initialized(&snmpCommunityMibBase.context); */
 error=snmpCommunityMibLoad(&context);
 /*@ assert object_stored: error == NO_ERROR && snmpCommunityMibBase.context == &context; */
 /*@ assert payload_unwritten: !\initialized((unsigned char *)&context); */
 error=snmpCommunityMibLoad(&context+1);
 /*@ assert one_past_stored: error == NO_ERROR && snmpCommunityMibBase.context == &context+1; */
 error=snmpCommunityMibLoad(&snmpCommunityMibBase);
 /*@ assert self_reference: error == NO_ERROR && snmpCommunityMibBase.context == (SnmpAgentContext *)&snmpCommunityMibBase; */
 error=snmpCommunityMibLoad(snmpCommunityMibBase.context);
 /*@ assert existing_pointer_stored: error == NO_ERROR && snmpCommunityMibBase.context == (SnmpAgentContext *)&snmpCommunityMibBase; */
 /*@ assert metadata_preserved: snmpCommunityMibBase.tempCommunity.status == saved; */
}
