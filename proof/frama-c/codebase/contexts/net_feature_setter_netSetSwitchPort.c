#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
#if (ETH_PORT_TAGGING_SUPPORT == ENABLED)
 NetInterface interface; NetContext net; interface.netContext=&net;
 uint32_t saved=Frama_C_unsigned_long_long_interval(0,UINT32_MAX); interface.linkSpeed=saved;
 uint8_t value=Frama_C_interval(0,255);
 error_t error=netSetSwitchPort(NULL,value);
 /*@ assert null_interface_rejected: error == ERROR_INVALID_PARAMETER; */
 /*@ assert initial_field_unwritten: !\initialized(&interface.port); */
 error=netSetSwitchPort(&interface,value);
 /*@ assert arbitrary_stored: error == NO_ERROR && interface.port == value; */
 /*@ assert selected_initialized: \initialized(&interface.port); */
 error=netSetSwitchPort(&interface,0);
 /*@ assert minimum_stored: error == NO_ERROR && interface.port == 0; */
 error=netSetSwitchPort(&interface,255);
 /*@ assert maximum_stored: error == NO_ERROR && interface.port == 255; */
 /*@ assert field_initialized: \initialized(&interface.port); */
 /*@ assert marker_preserved: interface.linkSpeed == saved; */
 /*@ assert network_pointer_preserved: interface.netContext == &net; */
 /*@ assert name_unwritten: !\initialized(&interface.name[0]); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
#else
 NetInterface interface;
 error_t error=netSetSwitchPort(NULL,0);
 /*@ assert disabled_null: error == ERROR_NOT_IMPLEMENTED; */
 error=netSetSwitchPort(&interface+1,0);
 /*@ assert disabled_one_past: error == ERROR_NOT_IMPLEMENTED; */
#endif
}
