#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 NetInterface interface; NetContext net; interface.netContext=&net;
 uint32_t saved=Frama_C_unsigned_long_long_interval(0,UINT32_MAX); interface.id=saved;
 uint_t value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interface.linkSpeed=value;
 uint_t result=netGetLinkSpeed(NULL);
 /*@ assert null_default: result == NIC_LINK_SPEED_UNKNOWN; */
 result=netGetLinkSpeed(&interface);
 /*@ assert arbitrary_read: result == value; */
 /*@ assert field_preserved: interface.linkSpeed == value; */
 interface.linkSpeed=0; result=netGetLinkSpeed(&interface);
 /*@ assert minimum_read: result == 0; */
 interface.linkSpeed=UINT32_MAX; result=netGetLinkSpeed(&interface);
 /*@ assert maximum_read: result == UINT32_MAX; */
 /*@ assert marker_preserved: interface.id == saved; */
 /*@ assert network_pointer_preserved: interface.netContext == &net; */
 /*@ assert name_unwritten: !\initialized(&interface.name[0]); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
}
