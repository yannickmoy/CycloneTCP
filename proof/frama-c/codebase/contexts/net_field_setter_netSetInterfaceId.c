#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 NetInterface interface; NetContext net; interface.netContext=&net;
 uint_t saved=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interface.linkSpeed=saved;
 uint32_t value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t error=netSetInterfaceId(NULL,value);
 /*@ assert null_interface_rejected: error == ERROR_INVALID_PARAMETER; */
 error=netSetInterfaceId(&interface,value);
 /*@ assert arbitrary_stored: error == NO_ERROR && interface.id == value; */
 error=netSetInterfaceId(&interface,0);
 /*@ assert zero_stored: error == NO_ERROR && interface.id == 0; */
 error=netSetInterfaceId(&interface,UINT32_MAX);
 /*@ assert maximum_stored: error == NO_ERROR && interface.id == UINT32_MAX; */
 /*@ assert field_initialized: \initialized(&interface.id); */
 /*@ assert marker_preserved: interface.linkSpeed == saved; */
 /*@ assert network_pointer_preserved: interface.netContext == &net; */
 /*@ assert name_unwritten: !\initialized(&interface.name[0]); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
}
