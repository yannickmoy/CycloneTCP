#include "ipv4/ipv4_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(IPV4_ADDR_LIST_SIZE==1 && sizeof(Ipv4AddrState)==4 && (Ipv4AddrState)-1>0,"Reviewed one-slot unsigned state profile");
void proofEvaGeneratedEntry(void) {
 NetInterface interface;Ipv4Addr key=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interface.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_INVALID;
 bool_t result=ipv4IsTentativeAddr(&interface,key);
 /*@ assert invalid: result==FALSE; */
 /*@ assert address_unread: !\initialized(&interface.ipv4Context.addrList[0].addr); */
 interface.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_VALID;
 result=ipv4IsTentativeAddr(&interface,key);
 /*@ assert valid_not_tentative: result==FALSE; */
 interface.ipv4Context.addrList[0].state=UINT32_MAX;
 result=ipv4IsTentativeAddr(&interface,key);
 /*@ assert unnamed: result==FALSE; */
 Ipv4AddrState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 Ipv4Addr address=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interface.ipv4Context.addrList[0].state=state;interface.ipv4Context.addrList[0].addr=address;
 if(state==IPV4_ADDR_STATE_TENTATIVE)result=ipv4IsTentativeAddr(&interface,key);
 else result=ipv4IsTentativeAddr(&interface,key);
 /*@ assert exact: result==((state==IPV4_ADDR_STATE_TENTATIVE && address==key)?TRUE:FALSE); */
 /*@ assert state_frame: interface.ipv4Context.addrList[0].state==state; */
 /*@ assert address_frame: interface.ipv4Context.addrList[0].addr==address; */
 interface.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_TENTATIVE;interface.ipv4Context.addrList[0].addr=key;
 result=ipv4IsTentativeAddr(&interface,key);
 /*@ assert match: result==TRUE; */
 /*@ assert network_unread: !\initialized(&interface.netContext); */
}
