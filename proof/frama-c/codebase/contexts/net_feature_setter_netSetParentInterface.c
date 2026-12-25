#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
#if (ETH_VIRTUAL_IF_SUPPORT == ENABLED || ETH_VLAN_SUPPORT == ENABLED || ETH_PORT_TAGGING_SUPPORT == ENABLED)
 NetInterface interface; NetContext net; interface.netContext=&net;
 uint32_t saved=Frama_C_unsigned_long_long_interval(0,UINT32_MAX); interface.linkSpeed=saved;
 NetInterface parent;
 error_t error=netSetParentInterface(NULL,&parent+1);
 /*@ assert null_interface_rejected: error == ERROR_INVALID_PARAMETER; */
 error=netSetParentInterface(&interface,NULL);
 /*@ assert null_parent_stored: error == NO_ERROR && interface.parent == \null; */
 error=netSetParentInterface(&interface,&interface);
 /*@ assert self_parent_stored: error == NO_ERROR && interface.parent == &interface; */
 error=netSetParentInterface(&interface,&parent);
 /*@ assert live_parent_stored: error == NO_ERROR && interface.parent == &parent; */
 /*@ assert parent_unwritten: !\initialized(&parent.netContext); */
 error=netSetParentInterface(&interface,&parent+1);
 /*@ assert one_past_parent_stored: error == NO_ERROR && interface.parent == &parent+1; */
 /*@ assert field_initialized: \initialized(&interface.parent); */
 /*@ assert marker_preserved: interface.linkSpeed == saved; */
 /*@ assert network_pointer_preserved: interface.netContext == &net; */
 /*@ assert name_unwritten: !\initialized(&interface.name[0]); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
#else
 NetInterface interface;
 error_t error=netSetParentInterface(NULL,0);
 /*@ assert disabled_null: error == ERROR_NOT_IMPLEMENTED; */
 error=netSetParentInterface(&interface+1,0);
 /*@ assert disabled_one_past: error == ERROR_NOT_IMPLEMENTED; */
#endif
}
