#include "core/nic.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if !(ETH_VIRTUAL_IF_SUPPORT == ENABLED || ETH_VLAN_SUPPORT == ENABLED || ETH_PORT_TAGGING_SUPPORT == ENABLED)
#error These controls require the enabled traversal
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed loop count");
void proofEvaGeneratedEntry(void) {NetContext net;NetInterface pool[3],outsider;net.numInterfaces=3;net.interfaces=pool;
 int p0=Frama_C_interval(0,3);NetInterface *parent0=p0==3 ? NULL : &pool[p0];pool[0].parent=parent0;pool[0].netContext=&net;
 int p1=Frama_C_interval(0,3);NetInterface *parent1=p1==3 ? NULL : &pool[p1];pool[1].parent=parent1;pool[1].netContext=&net;
 int p2=Frama_C_interval(0,3);NetInterface *parent2=p2==3 ? NULL : &pool[p2];pool[2].parent=parent2;pool[2].netContext=&net;
 int choice=Frama_C_interval(0,4);NetInterface *query=choice==4 ? NULL : &pool[choice];bool_t result;
 /*@ assert context_before_call_0: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_0: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
 result=nicIsParentInterface(&pool[0],query);
 /*@ assert boolean_0: result==FALSE || result==TRUE; */
 /*@ assert self_0: query==&pool[0] ==> result==TRUE; */
 /*@ assert null_0: query==\null ==> result==FALSE; */
 /*@ assert context_before_call_1: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_1: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
 result=nicIsParentInterface(&pool[1],query);
 /*@ assert boolean_1: result==FALSE || result==TRUE; */
 /*@ assert self_1: query==&pool[1] ==> result==TRUE; */
 /*@ assert null_1: query==\null ==> result==FALSE; */
 /*@ assert context_before_call_2: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_2: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
 result=nicIsParentInterface(&pool[2],query);
 /*@ assert boolean_2: result==FALSE || result==TRUE; */
 /*@ assert self_2: query==&pool[2] ==> result==TRUE; */
 /*@ assert null_2: query==\null ==> result==FALSE; */
 pool[0].parent=&pool[1];pool[1].parent=&pool[2];pool[2].parent=NULL;
 /*@ assert context_before_call_3: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_3: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
 result=nicIsParentInterface(&pool[0],&pool[0]);
 /*@ assert chain_0: result==TRUE; */
 /*@ assert context_before_call_4: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_4: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
 result=nicIsParentInterface(&pool[0],&pool[1]);
 /*@ assert chain_1: result==TRUE; */
 /*@ assert context_before_call_5: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_5: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
 result=nicIsParentInterface(&pool[0],&pool[2]);
 /*@ assert chain_2: result==TRUE; */
 /*@ assert context_before_call_6: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_6: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
 result=nicIsParentInterface(&pool[0],pool+3);
 /*@ assert missing_one_past: result==FALSE; */
 /*@ assert context_before_call_7: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_7: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
 result=nicIsParentInterface(&pool[0],&outsider);
 /*@ assert missing_outsider: result==FALSE; */
 /*@ assert context_before_call_8: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_8: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
 result=nicIsParentInterface(&pool[0],NULL);
 /*@ assert missing_null: result==FALSE; */
 pool[2].parent=&pool[0];
 /*@ assert context_before_call_9: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_9: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
result=nicIsParentInterface(&pool[0],&pool[2]);
 /*@ assert cycle_member: result==TRUE; */
 pool[0].parent=&pool[0];
 /*@ assert context_before_call_10: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_10: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
result=nicIsParentInterface(&pool[0],&pool[1]);
 /*@ assert self_cycle_missing: result==FALSE; */
 NetContext empty;NetInterface single;empty.numInterfaces=0;single.netContext=&empty;
 result=nicIsParentInterface(&single,&single);
 /*@ assert zero_count_self: result==FALSE; */
 result=nicIsParentInterface(&single,NULL);
 /*@ assert zero_count_null: result==FALSE; */
 /*@ assert empty_pool_unwritten: !\initialized(&empty.interfaces); */
 /*@ assert single_parent_unwritten: !\initialized(&single.parent); */
 /*@ assert outsider_unwritten: !\initialized(&outsider.id); */
}
