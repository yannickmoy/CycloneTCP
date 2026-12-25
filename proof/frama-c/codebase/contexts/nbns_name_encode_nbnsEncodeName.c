#include "netbios/nbns_common.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void) {
 char src[16];uint8_t dest[35];
 for(unsigned k=0;k<15;k++)src[k]=(char)Frama_C_interval(0,255);
 src[15]=0;
 size_t n=nbnsEncodeName(src,dest);
 /*@ assert length: n==34; */
 /*@ assert initialized: \initialized(dest+(0..33)); */
 /*@ assert envelope: dest[0]==32 && dest[31]=='A' && dest[32]=='A' && dest[33]==0; */
 /*@ assert untouched: !\initialized(dest+34); */
 /*@ assert letters: \forall integer k;1<=k<=32 ==> 'A'<=dest[k]<='P'; */
 uint8_t alias[35];for(unsigned k=0;k<15;k++)alias[k]=(uint8_t)Frama_C_interval(1,255);alias[15]=0;
 n=nbnsEncodeName((char *)alias,alias);
 /*@ assert alias_result: n==34 && alias[0]==32 && alias[33]==0 && !\initialized(alias+34); */
 uint8_t wildcard[35];n=nbnsEncodeName("*",wildcard);
 /*@ assert broadcast: n==34 && wildcard[1]=='C' && wildcard[2]=='K' && wildcard[33]==0; */
 /*@ assert broadcast_zero: \forall integer k;3<=k<=32 ==> wildcard[k]=='A'; */
 uint8_t empty[35];n=nbnsEncodeName("",empty);
 /*@ assert empty_result: n==34 && empty[1]=='C' && empty[2]=='A' && empty[33]==0; */
}
