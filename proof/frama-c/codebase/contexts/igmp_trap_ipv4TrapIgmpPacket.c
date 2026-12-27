#include "ipv4/ipv4_misc.c"
#include <__fc_builtin.h>
_Static_assert(sizeof(Ipv4Header)==20 && sizeof(EthHeader)==14,"Reviewed packed headers");
void proofEvaGeneratedEntry(void) {
Ipv4Header header;bool_t flag;
 header.fragmentOffset=HTONS(0x2000);
 flag=ipv4TrapIgmpPacket(&header);
 /*@ assert fragmented: flag==FALSE && !\initialized(&header.destAddr) && !\initialized(&header.protocol); */
 header.fragmentOffset=0;header.destAddr=IPV4_ADDR(127,0,0,1);
 flag=ipv4TrapIgmpPacket(&header);
 /*@ assert unicast: flag==FALSE && !\initialized(&header.protocol); */
 header.destAddr=IPV4_ADDR(224,0,0,1);header.protocol=2;
 flag=ipv4TrapIgmpPacket(&header);
 /*@ assert recognized: flag==TRUE; */
 header.protocol=17;
 flag=ipv4TrapIgmpPacket(&header);
 /*@ assert other_protocol: flag==FALSE; */
 header.fragmentOffset=HTONS(0xc000);header.protocol=2;
 flag=ipv4TrapIgmpPacket(&header);
 /*@ assert ignored_flags: flag==TRUE; */
 /*@ assert unused: !\initialized(&header.totalLength) && !\initialized(&header.headerChecksum); */

}
