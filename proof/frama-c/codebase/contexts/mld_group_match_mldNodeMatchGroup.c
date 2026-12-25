#include "mld/mld_node_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(Ipv6Addr)==16 && sizeof(MldNodeGroupState)==4 && (MldNodeGroupState)-1>0,"Reviewed address/enum layouts");
void proofEvaGeneratedEntry(void) {
 MldNodeGroup group,fresh;Ipv6Addr query;bool_t result;
 group.state=MLD_NODE_GROUP_STATE_NON_LISTENER;
 result=mldNodeMatchGroup(&group,NULL);
 /*@ assert inactive_null: result==FALSE; */
 result=mldNodeMatchGroup(&group,&query+1);
 /*@ assert inactive_one_past: result==FALSE; */
 /*@ assert inactive_addr_unwritten: !\initialized(&group.addr.b[0]); */
 /*@ assert inactive_query_unwritten: !\initialized(&query.b[0]); */
 query.b[0]=Frama_C_interval(0,255);group.addr.b[0]=query.b[0];
 query.b[1]=Frama_C_interval(0,255);group.addr.b[1]=query.b[1];
 query.b[2]=Frama_C_interval(0,255);group.addr.b[2]=query.b[2];
 query.b[3]=Frama_C_interval(0,255);group.addr.b[3]=query.b[3];
 query.b[4]=Frama_C_interval(0,255);group.addr.b[4]=query.b[4];
 query.b[5]=Frama_C_interval(0,255);group.addr.b[5]=query.b[5];
 query.b[6]=Frama_C_interval(0,255);group.addr.b[6]=query.b[6];
 query.b[7]=Frama_C_interval(0,255);group.addr.b[7]=query.b[7];
 query.b[8]=Frama_C_interval(0,255);group.addr.b[8]=query.b[8];
 query.b[9]=Frama_C_interval(0,255);group.addr.b[9]=query.b[9];
 query.b[10]=Frama_C_interval(0,255);group.addr.b[10]=query.b[10];
 query.b[11]=Frama_C_interval(0,255);group.addr.b[11]=query.b[11];
 query.b[12]=Frama_C_interval(0,255);group.addr.b[12]=query.b[12];
 query.b[13]=Frama_C_interval(0,255);group.addr.b[13]=query.b[13];
 query.b[14]=Frama_C_interval(0,255);group.addr.b[14]=query.b[14];
 query.b[15]=Frama_C_interval(0,255);group.addr.b[15]=query.b[15];
 MldNodeGroupState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 group.state=state;
 if(state==MLD_NODE_GROUP_STATE_NON_LISTENER)result=mldNodeMatchGroup(&group,&query);
 else result=mldNodeMatchGroup(&group,&query);
 /*@ assert arbitrary_equal: result==(state!=MLD_NODE_GROUP_STATE_NON_LISTENER); */
 /*@ assert state_preserved: group.state==state; */
 /*@ assert arbitrary_bytes_preserved: \forall integer k; 0<=k<16 ==> group.addr.b[k]==query.b[k]; */
 group.state=UINT32_MAX;
 result=mldNodeMatchGroup(&group,&group.addr);
 /*@ assert self_alias: result==TRUE; */
 query.b[0]=0;group.addr.b[0]=255;
 query.b[1]=0;group.addr.b[1]=255;
 query.b[2]=0;group.addr.b[2]=255;
 query.b[3]=0;group.addr.b[3]=255;
 query.b[4]=0;group.addr.b[4]=255;
 query.b[5]=0;group.addr.b[5]=255;
 query.b[6]=0;group.addr.b[6]=255;
 query.b[7]=0;group.addr.b[7]=255;
 query.b[8]=0;group.addr.b[8]=255;
 query.b[9]=0;group.addr.b[9]=255;
 query.b[10]=0;group.addr.b[10]=255;
 query.b[11]=0;group.addr.b[11]=255;
 query.b[12]=0;group.addr.b[12]=255;
 query.b[13]=0;group.addr.b[13]=255;
 query.b[14]=0;group.addr.b[14]=255;
 query.b[15]=0;group.addr.b[15]=255;
 result=mldNodeMatchGroup(&group,&query);
 /*@ assert wildcard: result==TRUE; */
 query.b[0]=1;result=mldNodeMatchGroup(&group,&query);
 /*@ assert first_byte_mismatch: result==FALSE; */
 query.b[0]=0;query.b[15]=1;result=mldNodeMatchGroup(&group,&query);
 /*@ assert last_byte_mismatch: result==FALSE; */
 /*@ assert unrelated_flag: !\initialized(&group.flag); */
 /*@ assert unrelated_timer: !\initialized(&group.timer.startTime); */
 query.b[15]=0;fresh.state=1;
 result=mldNodeMatchGroup(&fresh,&query);
 /*@ assert wildcard_unwritten_group: result==TRUE; */
 /*@ assert fresh_addr_unwritten: !\initialized(&fresh.addr.b[0]); */
 /*@ assert query_frame: query.b[0]==0 && query.b[15]==0; */
}
