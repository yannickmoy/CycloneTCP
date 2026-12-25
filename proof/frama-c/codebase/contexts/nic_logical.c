#include "core/nic.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 NetContext context; static NetInterface nodes[3];
 nodes[0].netContext=&context; nodes[1].netContext=&context; nodes[2].netContext=&context;
 nodes[0].parent=&nodes[1];nodes[1].parent=&nodes[2];nodes[2].parent=NULL;
 context.numInterfaces=3;nodes[2].macAddr.b[0]=2;
 NetInterface *result=nicGetLogicalInterface(&nodes[0]);
 /*@ assert found: result==&nodes[2]; */
 context.numInterfaces=0;
 result=nicGetLogicalInterface(&nodes[0]);
 /*@ assert empty: result==&nodes[0]; */
 context.numInterfaces=1;
 result=nicGetLogicalInterface(&nodes[0]);
 /*@ assert bounded: result==&nodes[1]; */
 nodes[1].parent=&nodes[0];context.numInterfaces=3;
 result=nicGetLogicalInterface(&nodes[0]);
 /*@ assert cycle_bounded: result==&nodes[1]; */
 nodes[0].macAddr.b[0]=2;context.numInterfaces=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 result=nicGetLogicalInterface(&nodes[0]);
 /*@ assert arbitrary_count_first_match: result==&nodes[0]; */
}
