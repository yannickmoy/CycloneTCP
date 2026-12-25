#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(NicDuplexMode)==sizeof(uint32_t) && (NicDuplexMode)-1>0,"Reviewed unsigned 32-bit enum profile");
void proofEvaGeneratedEntry(void) {
 NetInterface interface; NetContext net; interface.netContext=&net;
 uint32_t saved=Frama_C_unsigned_long_long_interval(0,UINT32_MAX); interface.id=saved;
 NicDuplexMode value=(NicDuplexMode)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interface.duplexMode=value;
 NicDuplexMode result=netGetDuplexMode(NULL);
 /*@ assert null_default: result == NIC_UNKNOWN_DUPLEX_MODE; */
 result=netGetDuplexMode(&interface);
 /*@ assert arbitrary_read: result == value; */
 /*@ assert field_preserved: interface.duplexMode == value; */
 interface.duplexMode=0; result=netGetDuplexMode(&interface);
 /*@ assert minimum_read: result == 0; */
 interface.duplexMode=(NicDuplexMode)UINT32_MAX; result=netGetDuplexMode(&interface);
 /*@ assert maximum_read: result == (NicDuplexMode)UINT32_MAX; */
 /*@ assert marker_preserved: interface.id == saved; */
 /*@ assert network_pointer_preserved: interface.netContext == &net; */
 /*@ assert name_unwritten: !\initialized(&interface.name[0]); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
}
