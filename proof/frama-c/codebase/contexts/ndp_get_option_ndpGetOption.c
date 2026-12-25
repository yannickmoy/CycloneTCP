#include "ipv6/ndp_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(NdpOption)==2 && sizeof(size_t)==8 && NDP_OPT_ANY==255,"Reviewed option format and selector");
void proofEvaGeneratedEntry(void) {
 uint8_t bytes[24];void *answer;uint8_t type=(uint8_t)Frama_C_interval(0,255);
 answer=ndpGetOption(NULL,0,type);
 /*@ assert zero: answer==\null; */
 answer=ndpGetOption(NULL,1,type);
 /*@ assert one: answer==\null; */
 answer=ndpGetOption(bytes+24,1,type);
 /*@ assert one_past: answer==\null; */
 bytes[0]=(uint8_t)Frama_C_interval(0,255);
 bytes[1]=(uint8_t)Frama_C_interval(0,255);
 bytes[2]=(uint8_t)Frama_C_interval(0,255);
 bytes[3]=(uint8_t)Frama_C_interval(0,255);
 bytes[4]=(uint8_t)Frama_C_interval(0,255);
 bytes[5]=(uint8_t)Frama_C_interval(0,255);
 bytes[6]=(uint8_t)Frama_C_interval(0,255);
 bytes[7]=(uint8_t)Frama_C_interval(0,255);
 bytes[8]=(uint8_t)Frama_C_interval(0,255);
 bytes[9]=(uint8_t)Frama_C_interval(0,255);
 bytes[10]=(uint8_t)Frama_C_interval(0,255);
 bytes[11]=(uint8_t)Frama_C_interval(0,255);
 bytes[12]=(uint8_t)Frama_C_interval(0,255);
 bytes[13]=(uint8_t)Frama_C_interval(0,255);
 bytes[14]=(uint8_t)Frama_C_interval(0,255);
 bytes[15]=(uint8_t)Frama_C_interval(0,255);
 bytes[16]=(uint8_t)Frama_C_interval(0,255);
 bytes[17]=(uint8_t)Frama_C_interval(0,255);
 bytes[18]=(uint8_t)Frama_C_interval(0,255);
 bytes[19]=(uint8_t)Frama_C_interval(0,255);
 bytes[20]=(uint8_t)Frama_C_interval(0,255);
 bytes[21]=(uint8_t)Frama_C_interval(0,255);
 bytes[22]=(uint8_t)Frama_C_interval(0,255);
 bytes[23]=(uint8_t)Frama_C_interval(0,255);
 bytes[0]=3;bytes[1]=0;answer=ndpGetOption(bytes,24,type);
 /*@ assert zero_length: answer==\null; */
 bytes[1]=255;answer=ndpGetOption(bytes,24,type);
 /*@ assert oversized: answer==\null; */
 bytes[1]=1;bytes[8]=4;bytes[9]=1;bytes[16]=3;bytes[17]=1;
 answer=ndpGetOption(bytes,24,3);
 /*@ assert first_duplicate: answer==&bytes[0]; */
 answer=ndpGetOption(bytes,24,255);
 /*@ assert wildcard: answer==&bytes[0]; */
 answer=ndpGetOption(bytes,24,4);
 /*@ assert second: answer==&bytes[8]; */
 answer=ndpGetOption(bytes,24,5);
 /*@ assert missing: answer==\null; */
 bytes[16]=5;bytes[17]=2;answer=ndpGetOption(bytes,24,5);
 /*@ assert truncated_match_rejected: answer==\null; */
 bytes[17]=0;answer=ndpGetOption(bytes,24,5);
 /*@ assert zero_tail: answer==\null; */
 /*@ assert frame: bytes[0]==3 && bytes[1]==1 && bytes[8]==4 && bytes[9]==1 && bytes[16]==5 && bytes[17]==0; */
 bytes[17]=1;answer=ndpGetOption(bytes,24,type);
 /*@ assert selected: answer==\null || answer==&bytes[0] || answer==&bytes[8] || answer==&bytes[16]; */
 /*@ assert initialized_result: answer!=\null ==> \initialized((uint8_t *)answer+(0 .. 7)); */
}
