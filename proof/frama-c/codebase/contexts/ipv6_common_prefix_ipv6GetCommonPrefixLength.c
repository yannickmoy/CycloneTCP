#include "ipv6/ipv6_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(Ipv6Addr)==16,"Reviewed IPv6 byte layout");
void proofEvaGeneratedEntry(void) {
 Ipv6Addr a,b,short_a,short_b;
 a.b[0]=Frama_C_interval(0,255);b.b[0]=Frama_C_interval(0,255);
 a.b[1]=Frama_C_interval(0,255);b.b[1]=Frama_C_interval(0,255);
 a.b[2]=Frama_C_interval(0,255);b.b[2]=Frama_C_interval(0,255);
 a.b[3]=Frama_C_interval(0,255);b.b[3]=Frama_C_interval(0,255);
 a.b[4]=Frama_C_interval(0,255);b.b[4]=Frama_C_interval(0,255);
 a.b[5]=Frama_C_interval(0,255);b.b[5]=Frama_C_interval(0,255);
 a.b[6]=Frama_C_interval(0,255);b.b[6]=Frama_C_interval(0,255);
 a.b[7]=Frama_C_interval(0,255);b.b[7]=Frama_C_interval(0,255);
 a.b[8]=Frama_C_interval(0,255);b.b[8]=Frama_C_interval(0,255);
 a.b[9]=Frama_C_interval(0,255);b.b[9]=Frama_C_interval(0,255);
 a.b[10]=Frama_C_interval(0,255);b.b[10]=Frama_C_interval(0,255);
 a.b[11]=Frama_C_interval(0,255);b.b[11]=Frama_C_interval(0,255);
 a.b[12]=Frama_C_interval(0,255);b.b[12]=Frama_C_interval(0,255);
 a.b[13]=Frama_C_interval(0,255);b.b[13]=Frama_C_interval(0,255);
 a.b[14]=Frama_C_interval(0,255);b.b[14]=Frama_C_interval(0,255);
 a.b[15]=Frama_C_interval(0,255);b.b[15]=Frama_C_interval(0,255);
 uint_t result=ipv6GetCommonPrefixLength(&a,&b);
 /*@ assert bounds: 0<=result<=128; */
 /*@ assert equal_prefix: \forall integer k;0<=k<result ==> (a.b[k/8] & (1 << (7-k%8))) == (b.b[k/8] & (1 << (7-k%8))); */
 /*@ assert first_difference: result<128 ==> (a.b[result/8] & (1 << (7-result%8))) != (b.b[result/8] & (1 << (7-result%8))); */
 result=ipv6GetCommonPrefixLength(&a,&a);
 /*@ assert self: result==128; */
 short_a.b[0]=0;short_b.b[0]=128;
 result=ipv6GetCommonPrefixLength(&short_a,&short_b);
 /*@ assert first_bit: result==0; */
 /*@ assert suffix_unread: !\initialized(&short_a.b[1]) && !\initialized(&short_b.b[1]); */
}
