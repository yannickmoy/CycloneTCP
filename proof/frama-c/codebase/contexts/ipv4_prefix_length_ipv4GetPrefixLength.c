#include "ipv4/ipv4_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 Ipv4Addr mask=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint_t result=ipv4GetPrefixLength(mask);
 /*@ assert bounds: 0<=result<=32; */
 /*@ assert prefix: \forall integer k;0<=k<result ==> ((uint32_t)NTOHL(mask) & (1 << (31-k))) != 0; */
 /*@ assert first_zero: result<32 ==> ((uint32_t)NTOHL(mask) & (1 << (31-result))) == 0; */
 result=ipv4GetPrefixLength(HTONL(0x00000000U));
 /*@ assert prefix_0: result==0; */
 result=ipv4GetPrefixLength(HTONL(0x80000000U));
 /*@ assert prefix_1: result==1; */
 result=ipv4GetPrefixLength(HTONL(0xFE000000U));
 /*@ assert prefix_7: result==7; */
 result=ipv4GetPrefixLength(HTONL(0xFF000000U));
 /*@ assert prefix_8: result==8; */
 result=ipv4GetPrefixLength(HTONL(0xFFFE0000U));
 /*@ assert prefix_15: result==15; */
 result=ipv4GetPrefixLength(HTONL(0xFFFF0000U));
 /*@ assert prefix_16: result==16; */
 result=ipv4GetPrefixLength(HTONL(0xFFFFFF00U));
 /*@ assert prefix_24: result==24; */
 result=ipv4GetPrefixLength(HTONL(0xFFFFFFFEU));
 /*@ assert prefix_31: result==31; */
 result=ipv4GetPrefixLength(HTONL(0xFFFFFFFFU));
 /*@ assert prefix_32: result==32; */
 result=ipv4GetPrefixLength(IPV4_ADDR(255,0,255,255));
 /*@ assert noncontiguous: result==8; */
 result=ipv4GetPrefixLength(IPV4_ADDR(127,255,255,255));
 /*@ assert first_bit_zero: result==0; */
}
