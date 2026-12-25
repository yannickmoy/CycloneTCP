#include "ipv4/ipv4_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(IPV4_ADDR_LIST_SIZE==1 && sizeof(Ipv4AddrState)==4 && (Ipv4AddrState)-1>0,"Reviewed one-slot uint32 profile");
void proofEvaGeneratedEntry(void) {
 NetInterface interface;bool_t result;
 result=ipv4IsBroadcastAddr(NULL,IPV4_BROADCAST_ADDR);
 /*@ assert global_null: result==TRUE; */
 result=ipv4IsBroadcastAddr(&interface+1,IPV4_BROADCAST_ADDR);
 /*@ assert global_one_past: result==TRUE; */
 interface.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_INVALID;
 result=ipv4IsBroadcastAddr(&interface,0);
 /*@ assert inactive: result==FALSE; */
 /*@ assert address_unread: !\initialized(&interface.ipv4Context.addrList[0].addr); */
 /*@ assert mask_unread: !\initialized(&interface.ipv4Context.addrList[0].subnetMask); */
 Ipv4AddrState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 Ipv4Addr key=Frama_C_unsigned_long_long_interval(0,UINT32_MAX),address=Frama_C_unsigned_long_long_interval(0,UINT32_MAX),mask=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interface.ipv4Context.addrList[0].state=state;interface.ipv4Context.addrList[0].addr=address;interface.ipv4Context.addrList[0].subnetMask=mask;
 if(key==IPV4_BROADCAST_ADDR)result=ipv4IsBroadcastAddr(&interface,key);
 else result=ipv4IsBroadcastAddr(&interface,key);
 /*@ assert exact: result==((key==IPV4_BROADCAST_ADDR || (state!=IPV4_ADDR_STATE_INVALID && (key & mask)==(address & mask) && mask!=IPV4_BROADCAST_ADDR && (key | mask)==IPV4_BROADCAST_ADDR))?TRUE:FALSE); */
 /*@ assert fields_frame: interface.ipv4Context.addrList[0].state==state && interface.ipv4Context.addrList[0].addr==address && interface.ipv4Context.addrList[0].subnetMask==mask; */
 /*@ assert unrelated_unread: !\initialized(&interface.netContext); */
 interface.ipv4Context.addrList[0].state=IPV4_ADDR_STATE_TENTATIVE;interface.ipv4Context.addrList[0].addr=IPV4_ADDR(192,0,2,1);interface.ipv4Context.addrList[0].subnetMask=IPV4_ADDR(255,255,255,0);
 result=ipv4IsBroadcastAddr(&interface,IPV4_ADDR(192,0,2,255));
 /*@ assert directed: result==TRUE; */
 result=ipv4IsBroadcastAddr(&interface,IPV4_ADDR(192,0,2,1));
 /*@ assert unicast: result==FALSE; */
 interface.ipv4Context.addrList[0].subnetMask=IPV4_BROADCAST_ADDR;
 result=ipv4IsBroadcastAddr(&interface,IPV4_ADDR(192,0,2,1));
 /*@ assert host_mask: result==FALSE; */
}
