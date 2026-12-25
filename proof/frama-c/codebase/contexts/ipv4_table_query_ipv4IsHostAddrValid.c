#include "ipv4/ipv4_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(IPV4_ADDR_LIST_SIZE==1 && sizeof(Ipv4AddrState)==4 && (Ipv4AddrState)-1>0,"Reviewed one-slot unsigned state profile");
void proofEvaGeneratedEntry(void) {
 NetInterface interface;Ipv4AddrState value=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interface.ipv4Context.addrList[0].state=value;bool_t result=ipv4IsHostAddrValid(&interface);
 /*@ assert exact: result==(value==IPV4_ADDR_STATE_VALID?TRUE:FALSE); */
 /*@ assert preserved: interface.ipv4Context.addrList[0].state==value; */
 interface.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_INVALID;result=ipv4IsHostAddrValid(&interface);
 /*@ assert invalid: result==FALSE; */
 interface.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_TENTATIVE;result=ipv4IsHostAddrValid(&interface);
 /*@ assert tentative: result==FALSE; */
 interface.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_VALID;result=ipv4IsHostAddrValid(&interface);
 /*@ assert valid: result==TRUE; */
 interface.ipv4Context.addrList[0].state=UINT32_MAX;result=ipv4IsHostAddrValid(&interface);
 /*@ assert unnamed: result==FALSE; */
 /*@ assert address_unread: !\initialized(&interface.ipv4Context.addrList[0].addr); */
 /*@ assert network_unread: !\initialized(&interface.netContext); */
}
