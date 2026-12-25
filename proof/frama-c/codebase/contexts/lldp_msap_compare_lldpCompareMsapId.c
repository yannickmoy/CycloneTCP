#include "lldp/lldp_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(size_t)==8 && sizeof(bool_t)==4,"Reviewed size and result domains");
void proofEvaGeneratedEntry(void) {
 LldpMsapId a,b;bool_t result;size_t value=Frama_C_unsigned_long_long_interval(1,SIZE_MAX);
 a.chassisIdLen=0;b.chassisIdLen=value;result=lldpCompareMsapId(&a,&b);
 /*@ assert full_length_mismatch: result==FALSE; */
 /*@ assert unused_chassis_pointers: !\initialized(&a.chassisId) && !\initialized(&b.chassisId); */
 /*@ assert unused_ports: !\initialized(&a.portIdLen) && !\initialized(&b.portIdLen); */
 a.chassisIdLen=value;b.chassisIdLen=0;result=lldpCompareMsapId(&a,&b);
 /*@ assert reverse_length_mismatch: result==FALSE; */
 uint8_t c1[4],c2[4],p1[4],p2[4];a.chassisIdLen=0;b.chassisIdLen=0;a.chassisId=c1+4;b.chassisId=c2+4;a.portIdLen=0;b.portIdLen=value;
 result=lldpCompareMsapId(&a,&b);
 /*@ assert full_port_mismatch: result==FALSE; */
 /*@ assert unused_port_pointers: !\initialized(&a.portId) && !\initialized(&b.portId); */
 b.portIdLen=0;a.portId=p1+4;b.portId=p2+4;result=lldpCompareMsapId(&a,&b);
 /*@ assert empty: result==TRUE; */
 /*@ assert empty_data_unwritten: !\initialized(&c1[0]) && !\initialized(&c2[0]) && !\initialized(&p1[0]) && !\initialized(&p2[0]); */
 c1[0]=(uint8_t)Frama_C_interval(0,255);c1[1]=(uint8_t)Frama_C_interval(0,255);c2[0]=c1[0];c2[1]=c1[1];p1[0]=(uint8_t)Frama_C_interval(0,255);p1[1]=(uint8_t)Frama_C_interval(0,255);p2[0]=p1[0];p2[1]=p1[1];
 a.chassisId=c1;b.chassisId=c2;a.chassisIdLen=2;b.chassisIdLen=2;a.portId=p1;b.portId=p2;a.portIdLen=2;b.portIdLen=2;
 result=lldpCompareMsapId(&a,&b);
 /*@ assert equal: result==TRUE; */
 result=lldpCompareMsapId(&a,&a);
 /*@ assert self: result==TRUE; */
 p2[1]=(uint8_t)(p1[1]^1);result=lldpCompareMsapId(&a,&b);
 /*@ assert different_port: result==FALSE; */
 c2[0]=(uint8_t)(c1[0]^1);result=lldpCompareMsapId(&a,&b);
 /*@ assert different_chassis: result==FALSE; */
 /*@ assert frames: c2[0]==(uint8_t)(c1[0]^1) && p2[1]==(uint8_t)(p1[1]^1) && a.chassisIdLen==2 && b.portIdLen==2; */
 /*@ assert unused_suffix: !\initialized(&c1[2]) && !\initialized(&p2[2]); */
 LldpMsapId first,second;uint8_t x[1]={'a'},y[1]={'b'};first.chassisId=x;second.chassisId=y;first.chassisIdLen=1;second.chassisIdLen=1;
 result=lldpCompareMsapId(&first,&second);
 /*@ assert early_bytes: result==FALSE; */
 /*@ assert early_ports_unread: !\initialized(&first.portIdLen) && !\initialized(&second.portIdLen); */
}
