#include "core/net.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 NetInterface interface; NetContext net; interface.netContext=&net;
 uint32_t saved=Frama_C_unsigned_long_long_interval(0,UINT32_MAX); interface.id=saved;
 bool_t value=Frama_C_interval(INT_MIN,INT_MAX);
 interface.linkState=value;
 bool_t result=netGetLinkState(NULL);
 /*@ assert null_default: result == FALSE; */
 result=netGetLinkState(&interface);
 /*@ assert arbitrary_read: result == value; */
 /*@ assert field_preserved: interface.linkState == value; */
 interface.linkState=INT_MIN; result=netGetLinkState(&interface);
 /*@ assert minimum_read: result == INT_MIN; */
 interface.linkState=INT_MAX; result=netGetLinkState(&interface);
 /*@ assert maximum_read: result == INT_MAX; */
 /*@ assert marker_preserved: interface.id == saved; */
 /*@ assert network_pointer_preserved: interface.netContext == &net; */
 /*@ assert name_unwritten: !\initialized(&interface.name[0]); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
}
