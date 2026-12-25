#include "ipv6/ipv6.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(Ipv6AddrState)==4 && (Ipv6AddrState)-1>0,"Reviewed unsigned index/state domains");
_Static_assert(IPV6_ADDR_LIST_SIZE==3,"Reviewed three-slot profile");
void proofEvaGeneratedEntry(void) {
 NetInterface interface;Ipv6AddrState result;
 result=ipv6GetGlobalAddrState(NULL,UINT_MAX);
 /*@ assert absent: result==IPV6_ADDR_STATE_INVALID; */
 result=ipv6GetGlobalAddrState(&interface+1,IPV6_ADDR_LIST_SIZE-1);
 /*@ assert invalid_one_past: result==IPV6_ADDR_STATE_INVALID; */
 Ipv6AddrState value0=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interface.ipv6Context.addrList[0].state=value0;
 result=ipv6GetGlobalAddrState(&interface,UINT_MAX);
 /*@ assert wrapped_slot: result==value0; */
 /*@ assert unread_next: !\initialized(&interface.ipv6Context.addrList[1].state); */
 Ipv6AddrState value1=Frama_C_unsigned_long_long_interval(0,UINT32_MAX),value2=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interface.ipv6Context.addrList[1].state=value1;interface.ipv6Context.addrList[2].state=value2;
 uint_t index=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);uint_t slot=index+1;
 if(slot==0)result=ipv6GetGlobalAddrState(&interface,index);
 else if(slot==1)result=ipv6GetGlobalAddrState(&interface,index);
 else if(slot==2)result=ipv6GetGlobalAddrState(&interface,index);
 else result=ipv6GetGlobalAddrState(&interface,index);
 /*@ assert exact: result==(slot==0?value0:slot==1?value1:slot==2?value2:IPV6_ADDR_STATE_INVALID); */
 /*@ assert preserved: interface.ipv6Context.addrList[0].state==value0 && interface.ipv6Context.addrList[1].state==value1 && interface.ipv6Context.addrList[2].state==value2; */
 interface.ipv6Context.addrList[0].state=IPV6_ADDR_STATE_PREFERRED;
 result=ipv6GetGlobalAddrState(&interface,UINT_MAX);
 /*@ assert wrap_is_not_invalid: result==IPV6_ADDR_STATE_PREFERRED && result!=IPV6_ADDR_STATE_INVALID; */
 /*@ assert network_unread: !\initialized(&interface.netContext); */
 /*@ assert link_unread: !\initialized(&interface.linkState); */
}
