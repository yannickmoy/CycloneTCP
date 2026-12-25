#include "ipv4/arp_cache.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(ARP_CACHE_SIZE==8 && sizeof(ArpState)==4 && (ArpState)-1>0,"Reviewed eight-slot unsigned state profile");
void proofEvaGeneratedEntry(void) {
 NetInterface interface;Ipv4Addr key=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interface.arpCache[0].state=ARP_STATE_INCOMPLETE;interface.arpCache[0].ipAddr=key;
 ArpCacheEntry *result=arpFindEntry(&interface,key);
 /*@ assert early: result==&interface.arpCache[0]; */
 /*@ assert suffix_unread: !\initialized(&interface.arpCache[1].state); */
 interface.arpCache[0].state=ARP_STATE_NONE;
 interface.arpCache[1].state=ARP_STATE_NONE;
 interface.arpCache[2].state=ARP_STATE_NONE;
 interface.arpCache[3].state=ARP_STATE_NONE;
 interface.arpCache[4].state=ARP_STATE_NONE;
 interface.arpCache[5].state=ARP_STATE_NONE;
 interface.arpCache[6].state=ARP_STATE_NONE;
 interface.arpCache[7].state=ARP_STATE_NONE;
 result=arpFindEntry(&interface,key);
 /*@ assert empty: result==\null; */
 /*@ assert free_key_unread: !\initialized(&interface.arpCache[1].ipAddr); */
 ArpState owner=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 interface.arpCache[0].state=owner;interface.arpCache[0].ipAddr=0;
 interface.arpCache[1].state=owner;interface.arpCache[1].ipAddr=UINT32_MAX;
 interface.arpCache[2].state=owner;interface.arpCache[2].ipAddr=0x80000000U;
 interface.arpCache[3].state=owner;interface.arpCache[3].ipAddr=0;
 interface.arpCache[4].state=owner;interface.arpCache[4].ipAddr=UINT32_MAX;
 interface.arpCache[5].state=owner;interface.arpCache[5].ipAddr=0x80000000U;
 interface.arpCache[6].state=owner;interface.arpCache[6].ipAddr=0;
 interface.arpCache[7].state=owner;interface.arpCache[7].ipAddr=UINT32_MAX;
 if(owner==ARP_STATE_NONE)result=arpFindEntry(&interface,key);
 else result=arpFindEntry(&interface,key);
 /*@ assert first: result==(owner==ARP_STATE_NONE?(ArpCacheEntry *)\null:key==0?&interface.arpCache[0]:key==UINT32_MAX?&interface.arpCache[1]:key==0x80000000U?&interface.arpCache[2]:(ArpCacheEntry *)\null); */
 /*@ assert unchanged: \forall integer k;0<=k<ARP_CACHE_SIZE ==> interface.arpCache[k].state==owner; */
 interface.arpCache[0].state=ARP_STATE_PERMANENT;
 interface.arpCache[1].state=ARP_STATE_PERMANENT;
 interface.arpCache[2].state=ARP_STATE_PERMANENT;
 interface.arpCache[3].state=ARP_STATE_PERMANENT;
 interface.arpCache[4].state=ARP_STATE_PERMANENT;
 interface.arpCache[5].state=ARP_STATE_PERMANENT;
 interface.arpCache[6].state=ARP_STATE_PERMANENT;
 interface.arpCache[7].state=ARP_STATE_PERMANENT;
 interface.arpCache[0].state=ARP_STATE_NONE;result=arpFindEntry(&interface,0);
 /*@ assert second_duplicate: result==&interface.arpCache[3]; */
 interface.arpCache[3].state=ARP_STATE_NONE;result=arpFindEntry(&interface,0);
 /*@ assert third_duplicate: result==&interface.arpCache[6]; */
 interface.arpCache[6].state=ARP_STATE_NONE;result=arpFindEntry(&interface,0);
 /*@ assert absent_key: result==\null; */
 /*@ assert network_unread: !\initialized(&interface.netContext); */
 /*@ assert queue_unread: !\initialized(&interface.arpCache[0].queueSize); */
}
