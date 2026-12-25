#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
#if (ETH_VLAN_SUPPORT == ENABLED)
 NetInterface interface; NetContext net; interface.netContext=&net;
 uint32_t saved=Frama_C_unsigned_long_long_interval(0,UINT32_MAX); interface.linkSpeed=saved;
 uint16_t value=Frama_C_interval(0,65535);
 error_t error=netSetVlanId(NULL,value);
 /*@ assert null_interface_rejected: error == ERROR_INVALID_PARAMETER; */
 error=netSetVlanId(&interface+1,4095);
 /*@ assert one_past_bad_value: error == ERROR_INVALID_PARAMETER; */
 /*@ assert initial_field_unwritten: !\initialized(&interface.vlanId); */
 error=netSetVlanId(&interface,value);
 if((value & VLAN_VID_MASK) == VLAN_VID_MASK) {
 /*@ assert value_rejected: error == ERROR_INVALID_PARAMETER; */
 /*@ assert rejected_storage_unwritten: !\initialized(&interface.vlanId); */
 } else {
 /*@ assert arbitrary_stored: error == NO_ERROR && interface.vlanId == value; */
 /*@ assert selected_initialized: \initialized(&interface.vlanId); */
 }
 error=netSetVlanId(&interface,0);
 /*@ assert minimum_stored: error == NO_ERROR && interface.vlanId == 0; */
 error=netSetVlanId(&interface,65534);
 /*@ assert maximum_stored: error == NO_ERROR && interface.vlanId == 65534; */
 error=netSetVlanId(&interface,65535);
 /*@ assert maximum_rejected: error == ERROR_INVALID_PARAMETER; */
 /*@ assert rejection_preserves_field: interface.vlanId == 65534; */
 /*@ assert field_initialized: \initialized(&interface.vlanId); */
 /*@ assert marker_preserved: interface.linkSpeed == saved; */
 /*@ assert network_pointer_preserved: interface.netContext == &net; */
 /*@ assert name_unwritten: !\initialized(&interface.name[0]); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
#else
 NetInterface interface;
 error_t error=netSetVlanId(NULL,0);
 /*@ assert disabled_null: error == ERROR_NOT_IMPLEMENTED; */
 error=netSetVlanId(&interface+1,0);
 /*@ assert disabled_one_past: error == ERROR_NOT_IMPLEMENTED; */
#endif
}
