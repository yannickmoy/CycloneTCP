#include "nat/nat_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(bool_t)==4 && (bool_t)-1<0,"Reviewed count and enable domains");
_Static_assert(NAT_MAX_PRIVATE_INTERFACES==4,"Bounded caller table shape");
void proofEvaGeneratedEntry(void) {
 NatContext context;NetInterface nodes[2];
 NetInterface *query=Frama_C_interval(0,1)?nodes:nodes+2;
 bool_t result=natIsPublicInterface(NULL,query);
 /*@ assert absent: result==FALSE; */
 context.running=0;result=natIsPublicInterface(&context,query);
 /*@ assert inactive: result==FALSE; */
 /*@ assert unread_pointer: !\initialized(&context.publicInterface); */
 bool_t enabled=Frama_C_interval(INT_MIN,INT_MAX);context.running=enabled;
 NetInterface *stored=Frama_C_interval(0,1)?nodes:NULL;context.publicInterface=stored;
 if(enabled<0)result=natIsPublicInterface(&context,query);
 else if(enabled==0)result=natIsPublicInterface(&context,query);
 else result=natIsPublicInterface(&context,query);
 /*@ assert exact: result==(enabled!=0 && stored==query?TRUE:FALSE); */
 /*@ assert fields: context.running==enabled && context.publicInterface==stored; */
 context.running=INT_MIN;context.publicInterface=NULL;result=natIsPublicInterface(&context,NULL);
 /*@ assert null_match: result==TRUE; */
 context.publicInterface=nodes+2;result=natIsPublicInterface(&context,nodes+2);
 /*@ assert one_past_match: result==TRUE; */
 result=natIsPublicInterface(&context,nodes+1);
 /*@ assert distinct: result==FALSE; */
 /*@ assert unrelated_count: !\initialized(&context.numPrivateInterfaces); */
 /*@ assert unrelated_table: !\initialized(&context.privateInterfaces[0]); */
 /*@ assert target_unread: !\initialized(&nodes[0].netContext); */
}
