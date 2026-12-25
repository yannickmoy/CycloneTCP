#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
#if (ETH_SUPPORT == ENABLED)
 NetInterface interface; NetContext net; interface.netContext=&net;
 uint32_t saved=Frama_C_unsigned_long_long_interval(0,UINT32_MAX); interface.linkSpeed=saved;
 uint8_t value=Frama_C_interval(0,255);
 error_t error=netSetPhyAddr(NULL,value);
 /*@ assert null_interface_rejected: error == ERROR_INVALID_PARAMETER; */
 error=netSetPhyAddr(&interface+1,32);
 /*@ assert one_past_bad_value: error == ERROR_OUT_OF_RANGE; */
 /*@ assert initial_field_unwritten: !\initialized(&interface.phyAddr); */
 error=netSetPhyAddr(&interface,value);
 if(value >= 32) {
 /*@ assert value_rejected: error == ERROR_OUT_OF_RANGE; */
 /*@ assert rejected_storage_unwritten: !\initialized(&interface.phyAddr); */
 } else {
 /*@ assert arbitrary_stored: error == NO_ERROR && interface.phyAddr == value; */
 /*@ assert selected_initialized: \initialized(&interface.phyAddr); */
 }
 error=netSetPhyAddr(&interface,0);
 /*@ assert minimum_stored: error == NO_ERROR && interface.phyAddr == 0; */
 error=netSetPhyAddr(&interface,31);
 /*@ assert maximum_stored: error == NO_ERROR && interface.phyAddr == 31; */
 error=netSetPhyAddr(&interface,255);
 /*@ assert maximum_rejected: error == ERROR_OUT_OF_RANGE; */
 /*@ assert rejection_preserves_field: interface.phyAddr == 31; */
 /*@ assert field_initialized: \initialized(&interface.phyAddr); */
 /*@ assert marker_preserved: interface.linkSpeed == saved; */
 /*@ assert network_pointer_preserved: interface.netContext == &net; */
 /*@ assert name_unwritten: !\initialized(&interface.name[0]); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
#else
 NetInterface interface;
 error_t error=netSetPhyAddr(NULL,0);
 /*@ assert disabled_null: error == ERROR_NOT_IMPLEMENTED; */
 error=netSetPhyAddr(&interface+1,0);
 /*@ assert disabled_one_past: error == ERROR_NOT_IMPLEMENTED; */
#endif
}
