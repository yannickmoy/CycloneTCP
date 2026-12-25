#include "core/nic.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if (ETH_VMAN_SUPPORT != ENABLED)
#error Identifier controls require the enabled traversal
#endif
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed unsigned loop count");
void proofEvaGeneratedEntry(void) {
 NetContext net;NetInterface pool[3];net.numInterfaces=3;net.interfaces=pool;
 uint_t choice0=Frama_C_interval(0,3);NetInterface *parent0=choice0==3 ? NULL : &pool[choice0];
 uint16_t value0=Frama_C_interval(0,65535);pool[0].parent=parent0;pool[0].vmanId=value0;pool[0].netContext=&net;
 uint_t choice1=Frama_C_interval(0,3);NetInterface *parent1=choice1==3 ? NULL : &pool[choice1];
 uint16_t value1=Frama_C_interval(0,65535);pool[1].parent=parent1;pool[1].vmanId=value1;pool[1].netContext=&net;
 uint_t choice2=Frama_C_interval(0,3);NetInterface *parent2=choice2==3 ? NULL : &pool[choice2];
 uint16_t value2=Frama_C_interval(0,65535);pool[2].parent=parent2;pool[2].vmanId=value2;pool[2].netContext=&net;
 /*@ assert context_before_call_0: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_0: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
 uint16_t result=nicGetVmanId(&pool[0]);
 /*@ assert returned_pool_value0: result==value0 || result==value1 || result==value2; */
 /*@ assert context_before_call_1: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_1: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
 result=nicGetVmanId(&pool[1]);
 /*@ assert returned_pool_value1: result==value0 || result==value1 || result==value2; */
 /*@ assert context_before_call_2: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_2: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
 result=nicGetVmanId(&pool[2]);
 /*@ assert returned_pool_value2: result==value0 || result==value1 || result==value2; */
 /*@ assert preserved_0: pool[0].vmanId==value0 && pool[0].parent==parent0; */
 /*@ assert preserved_1: pool[1].vmanId==value1 && pool[1].parent==parent1; */
 /*@ assert preserved_2: pool[2].vmanId==value2 && pool[2].parent==parent2; */
 pool[0].parent=&pool[1];pool[1].parent=&pool[2];pool[2].parent=&pool[0];
 pool[0].vmanId=0;pool[1].vmanId=0;pool[2].vmanId=77;
 /*@ assert context_before_call_3: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_3: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
 result=nicGetVmanId(&pool[0]);
 /*@ assert inherited_identifier: result==77; */
 pool[2].vmanId=0;
 /*@ assert context_before_call_4: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_4: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
result=nicGetVmanId(&pool[0]);
 /*@ assert bounded_zero_cycle: result==0; */
 pool[0].parent=&pool[0];
 /*@ assert context_before_call_5: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_5: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
result=nicGetVmanId(&pool[0]);
 /*@ assert bounded_self_cycle: result==0; */
 pool[0].vmanId=65535;
 /*@ assert context_before_call_6: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_6: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
result=nicGetVmanId(&pool[0]);
 /*@ assert full_field_value: result==65535; */
 pool[0].parent=NULL;pool[0].vmanId=0;
 /*@ assert terminal_context_preserved: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert terminal_links: pool[0].parent==\null && pool[1].parent==&pool[2] && pool[2].parent==&pool[0]; */
 /*@ assert terminal_exact_membership: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
 /*@ assert terminal_pool_closed: \forall integer k;0<=k<3 ==> (pool[k].parent==\null || pool[k].parent==&pool[0] || pool[k].parent==&pool[1] || pool[k].parent==&pool[2]); */
 /*@ assert context_before_call_7: pool[0].netContext==&net && pool[1].netContext==&net && pool[2].netContext==&net && net.interfaces==pool && net.numInterfaces==3; */
 /*@ assert membership_before_call_7: \forall integer k;0<=k<net.numInterfaces ==> (net.interfaces[k].parent==\null || (\exists integer j;0<=j<net.numInterfaces &&net.interfaces[k].parent==net.interfaces+j)); */
 result=nicGetVmanId(&pool[0]);
 /*@ assert terminal_zero: result==0; */
 NetContext empty;NetInterface single;empty.numInterfaces=0;single.netContext=&empty;single.vmanId=value0;
 result=nicGetVmanId(&single);
 /*@ assert zero_count_value: result==value0; */
 /*@ assert zero_pool_unwritten: !\initialized(&empty.interfaces); */
 /*@ assert zero_parent_unwritten: !\initialized(&single.parent); */
 /*@ assert driver_unwritten: !\initialized(&single.nicDriver); */
}
