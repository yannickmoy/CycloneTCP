#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
#if (ETH_SUPPORT == ENABLED)
 NetInterface interface; NetContext net; interface.netContext=&net;
 uint32_t saved=Frama_C_unsigned_long_long_interval(0,UINT32_MAX); interface.linkSpeed=saved;
 bool_t value=Frama_C_interval(INT_MIN,INT_MAX);
 error_t error=netEnablePromiscuousMode(NULL,value);
 /*@ assert null_interface_rejected: error == ERROR_INVALID_PARAMETER; */
 /*@ assert initial_field_unwritten: !\initialized(&interface.promiscuous); */
 error=netEnablePromiscuousMode(&interface,value);
 /*@ assert arbitrary_stored: error == NO_ERROR && interface.promiscuous == value; */
 /*@ assert selected_initialized: \initialized(&interface.promiscuous); */
 error=netEnablePromiscuousMode(&interface,INT_MIN);
 /*@ assert minimum_stored: error == NO_ERROR && interface.promiscuous == INT_MIN; */
 error=netEnablePromiscuousMode(&interface,INT_MAX);
 /*@ assert maximum_stored: error == NO_ERROR && interface.promiscuous == INT_MAX; */
 /*@ assert field_initialized: \initialized(&interface.promiscuous); */
 /*@ assert marker_preserved: interface.linkSpeed == saved; */
 /*@ assert network_pointer_preserved: interface.netContext == &net; */
 /*@ assert name_unwritten: !\initialized(&interface.name[0]); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
#else
 NetInterface interface;
 error_t error=netEnablePromiscuousMode(NULL,0);
 /*@ assert disabled_null: error == ERROR_INVALID_PARAMETER; */
 error=netEnablePromiscuousMode(&interface+1,0);
 /*@ assert disabled_one_past: error == NO_ERROR; */
#endif
}
