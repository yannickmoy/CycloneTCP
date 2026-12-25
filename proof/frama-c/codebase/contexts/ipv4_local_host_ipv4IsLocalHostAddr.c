#include "ipv4/ipv4_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(IPV4_ADDR_LIST_SIZE==1 && sizeof(uint_t)==4 && sizeof(Ipv4AddrState)==4 && (Ipv4AddrState)-1>0,"Reviewed one-slot uint32 profile");
void proofEvaGeneratedEntry(void) {
 NetContext context;NetInterface interfaces[3];bool_t result;
 result=ipv4IsLocalHostAddr(NULL,IPV4_ADDR(127,0,0,0));
 /*@ assert loopback_null: result==TRUE; */
 result=ipv4IsLocalHostAddr(&context+1,IPV4_ADDR(127,255,255,255));
 /*@ assert loopback_one_past: result==TRUE; */
 context.numInterfaces=0;result=ipv4IsLocalHostAddr(&context,0);
 /*@ assert empty: result==FALSE; */
 /*@ assert table_unread: !\initialized(&context.interfaces); */
 context.interfaces=interfaces;context.numInterfaces=3;
 Ipv4Addr key=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interfaces[0].ipv4Context.addrList[0].state=IPV4_ADDR_STATE_VALID;interfaces[0].ipv4Context.addrList[0].addr=key;
 if(ipv4IsLoopbackAddr(key))result=ipv4IsLocalHostAddr(&context,key);
 else result=ipv4IsLocalHostAddr(&context,key);
 /*@ assert early: result==TRUE; */
 /*@ assert suffix_unread: !\initialized(&interfaces[1].ipv4Context.addrList[0].state); */
 interfaces[0].ipv4Context.addrList[0].state=IPV4_ADDR_STATE_INVALID;
 interfaces[1].ipv4Context.addrList[0].state=IPV4_ADDR_STATE_TENTATIVE;
 interfaces[2].ipv4Context.addrList[0].state=UINT32_MAX;
 if(ipv4IsLoopbackAddr(key))result=ipv4IsLocalHostAddr(&context,key);
 else result=ipv4IsLocalHostAddr(&context,key);
 /*@ assert inactive: result==(ipv4IsLoopbackAddr(key)?TRUE:FALSE); */
 /*@ assert inactive_address_unread: !\initialized(&interfaces[1].ipv4Context.addrList[0].addr); */
 Ipv4AddrState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interfaces[1].ipv4Context.addrList[0].state=state;interfaces[1].ipv4Context.addrList[0].addr=key;
 if(ipv4IsLoopbackAddr(key))result=ipv4IsLocalHostAddr(&context,key);
 else if(state==IPV4_ADDR_STATE_VALID)result=ipv4IsLocalHostAddr(&context,key);
 else result=ipv4IsLocalHostAddr(&context,key);
 /*@ assert state_exact: result==((ipv4IsLoopbackAddr(key) || state==IPV4_ADDR_STATE_VALID)?TRUE:FALSE); */
 /*@ assert state_frame: interfaces[1].ipv4Context.addrList[0].state==state; */
 /*@ assert key_frame: interfaces[1].ipv4Context.addrList[0].addr==key; */
 /*@ assert metadata_frame: context.numInterfaces==3 && context.interfaces==&interfaces[0]; */
 /*@ assert unrelated_unread: !\initialized(&interfaces[0].netContext); */
}
