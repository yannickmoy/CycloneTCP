#include "lldp/lldp_mgmt.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(size_t)==8,"Reviewed unsigned count/index and lengths");
void proofEvaGeneratedEntry(void) {
 LldpAgentContext context;LldpNeighborEntry entries[4],shortEntry;LldpNeighborEntry *result;
 uint32_t time=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint_t port=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint32_t index=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 context.numNeighbors=0;
 result=lldpMgmtFindRemoteTableEntry(&context,time,port,index);
 /*@ assert empty_unwritten_table: result==\null; */
 /*@ assert table_pointer_unwritten: !\initialized(&context.neighbors); */
 context.neighbors=NULL;result=lldpMgmtFindRemoteTableEntry(&context,time,port,index);
 /*@ assert empty_null: result==\null; */
 context.neighbors=entries+4;result=lldpMgmtFindRemoteTableEntry(&context,time,port,index);
 /*@ assert empty_one_past: result==\null; */
 entries[0].rxInfo.length=0;
 entries[1].rxInfo.length=1;entries[1].timeMark=7;entries[1].portIndex=8;entries[1].index=9;
 entries[2].rxInfo.length=SIZE_MAX;entries[2].timeMark=7;entries[2].portIndex=8;entries[2].index=9;
 entries[3].rxInfo.length=SIZE_MAX;entries[3].timeMark=UINT32_MAX;entries[3].portIndex=UINT32_MAX;entries[3].index=UINT32_MAX;
 context.neighbors=entries;context.numNeighbors=4;
 result=lldpMgmtFindRemoteTableEntry(&context,time,port,index);
 /*@ assert first_duplicate: time==7 && port==8 && index==9 ==> result==&entries[1]; */
 /*@ assert full_width: time==UINT32_MAX && port==UINT32_MAX && index==UINT32_MAX ==> result==&entries[3]; */
 /*@ assert absent: !(time==7 && port==8 && index==9) && !(time==UINT32_MAX && port==UINT32_MAX && index==UINT32_MAX) ==> result==\null; */
 /*@ assert inactive_key_unwritten: !\initialized(&entries[0].timeMark) && !\initialized(&entries[0].portIndex) && !\initialized(&entries[0].index); */
 /*@ assert payload_unwritten: !\initialized(&entries[1].rxInfo.data[0]); */
 result=lldpMgmtFindRemoteTableEntry(&context,7,8,9);
 /*@ assert exact_first: result==&entries[1]; */
 result=lldpMgmtFindRemoteTableEntry(&context,UINT32_MAX,UINT32_MAX,UINT32_MAX);
 /*@ assert exact_last: result==&entries[3]; */
 shortEntry.rxInfo.length=1;shortEntry.timeMark=0;context.neighbors=&shortEntry;context.numNeighbors=1;
 result=lldpMgmtFindRemoteTableEntry(&context,1,1,1);
 /*@ assert time_mismatch: result==\null; */
 /*@ assert skipped_port: !\initialized(&shortEntry.portIndex); */
 /*@ assert skipped_index: !\initialized(&shortEntry.index); */
 shortEntry.timeMark=1;shortEntry.portIndex=0;
 result=lldpMgmtFindRemoteTableEntry(&context,1,1,1);
 /*@ assert port_mismatch: result==\null; */
 /*@ assert index_still_unwritten: !\initialized(&shortEntry.index); */
 shortEntry.portIndex=1;shortEntry.index=UINT32_MAX;
 result=lldpMgmtFindRemoteTableEntry(&context,1,1,UINT32_MAX);
 /*@ assert short_circuit_match: result==&shortEntry; */
 /*@ assert ttl_unwritten: !\initialized(&shortEntry.rxInfoTTL); */
 /*@ assert payload_pos_unwritten: !\initialized(&shortEntry.rxInfo.pos); */
 /*@ assert context_interface_unwritten: !\initialized(&context.interface); */
}
