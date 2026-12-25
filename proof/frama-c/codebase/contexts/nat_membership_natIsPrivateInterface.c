#include "nat/nat_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(bool_t)==4 && (bool_t)-1<0,"Reviewed count and enable domains");
_Static_assert(NAT_MAX_PRIVATE_INTERFACES==4,"Bounded caller table shape");
void proofEvaGeneratedEntry(void) {
 NatContext context;NetInterface nodes[2];bool_t result;
 result=natIsPrivateInterface(NULL,NULL);
 /*@ assert absent: result==FALSE; */
 context.running=0;result=natIsPrivateInterface(&context,nodes);
 /*@ assert inactive: result==FALSE; */
 /*@ assert count_unread: !\initialized(&context.numPrivateInterfaces); */
 context.running=INT_MIN;context.numPrivateInterfaces=0;result=natIsPrivateInterface(&context,NULL);
 /*@ assert empty: result==FALSE; */
 /*@ assert table_unread: !\initialized(&context.privateInterfaces[0]); */
 context.numPrivateInterfaces=UINT32_MAX;context.privateInterfaces[0]=nodes+2;
 result=natIsPrivateInterface(&context,nodes+2);
 /*@ assert early_max_count: result==TRUE; */
 /*@ assert suffix_unread: !\initialized(&context.privateInterfaces[1]); */
 context.privateInterfaces[0]=NULL;context.privateInterfaces[1]=nodes;context.privateInterfaces[2]=nodes;context.privateInterfaces[3]=nodes+2;
 uint_t count=Frama_C_interval(0,4);bool_t enabled=Frama_C_interval(INT_MIN,INT_MAX);
 context.numPrivateInterfaces=count;context.running=enabled;
 int choice=Frama_C_interval(0,3);NetInterface *query;
 if(choice==0)query=NULL;else if(choice==1)query=nodes;else if(choice==2)query=nodes+1;else query=nodes+2;
 if(enabled<0){
 if(count==0)result=natIsPrivateInterface(&context,query);
 else if(count==1)result=natIsPrivateInterface(&context,query);
 else if(count==2)result=natIsPrivateInterface(&context,query);
 else if(count==3)result=natIsPrivateInterface(&context,query);
 else result=natIsPrivateInterface(&context,query);
 }else if(enabled==0){
 if(count==0)result=natIsPrivateInterface(&context,query);
 else if(count==1)result=natIsPrivateInterface(&context,query);
 else if(count==2)result=natIsPrivateInterface(&context,query);
 else if(count==3)result=natIsPrivateInterface(&context,query);
 else result=natIsPrivateInterface(&context,query);
 }else{
 if(count==0)result=natIsPrivateInterface(&context,query);
 else if(count==1)result=natIsPrivateInterface(&context,query);
 else if(count==2)result=natIsPrivateInterface(&context,query);
 else if(count==3)result=natIsPrivateInterface(&context,query);
 else result=natIsPrivateInterface(&context,query);
 }
 /*@ assert exact: result==(enabled!=0 && (\exists integer k;0<=k<count && context.privateInterfaces[k]==query)?TRUE:FALSE); */
 /*@ assert count_preserved: context.numPrivateInterfaces==count && context.running==enabled; */
 context.running=INT_MAX;context.numPrivateInterfaces=UINT32_MAX;context.privateInterfaces[3]=nodes+1;
 result=natIsPrivateInterface(&context,nodes+1);
 /*@ assert final_slot_max_count: result==TRUE; */
 context.numPrivateInterfaces=4;result=natIsPrivateInterface(&context,nodes+2);
 /*@ assert missing: result==FALSE; */
 result=natIsPrivateInterface(&context,NULL);
 /*@ assert null_match: result==TRUE; */
 /*@ assert unrelated_public: !\initialized(&context.publicInterface); */
 /*@ assert target_unread: !\initialized(&nodes[0].netContext); */
}
