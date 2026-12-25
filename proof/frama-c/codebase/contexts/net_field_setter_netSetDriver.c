#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 NetInterface interface; NetContext net; interface.netContext=&net;
 uint_t saved=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interface.linkSpeed=saved;
 NicDriver driver;
 error_t error=netSetDriver(NULL,&driver+1);
 /*@ assert null_interface_rejected: error == ERROR_INVALID_PARAMETER; */
 error=netSetDriver(&interface+1,NULL);
 /*@ assert one_past_interface_null_driver: error == ERROR_INVALID_PARAMETER; */
 error=netSetDriver(&interface,NULL);
 /*@ assert null_driver_rejected: error == ERROR_INVALID_PARAMETER; */
 /*@ assert rejected_storage_unwritten: !\initialized(&interface.nicDriver); */
 error=netSetDriver(&interface,&driver);
 /*@ assert live_driver_stored: error == NO_ERROR && interface.nicDriver == &driver; */
 /*@ assert pointee_unwritten: !\initialized(&driver.init); */
 error=netSetDriver(&interface,&driver+1);
 /*@ assert one_past_driver_stored: error == NO_ERROR && interface.nicDriver == &driver+1; */
 /*@ assert field_initialized: \initialized(&interface.nicDriver); */
 /*@ assert marker_preserved: interface.linkSpeed == saved; */
 /*@ assert network_pointer_preserved: interface.netContext == &net; */
 /*@ assert name_unwritten: !\initialized(&interface.name[0]); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
}
