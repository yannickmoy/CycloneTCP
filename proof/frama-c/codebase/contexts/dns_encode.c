#include "dns/dns_common.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint_t)==4,"Reviewed size/index widths");
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;uint8_t dest[70];uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 box.left=marker;box.right=marker;box.dest[69]=123;
 char empty[1]={0},dot[2]={'.',0},one[2]={'a',0},two[4]={'a','.','b',0};
 char trailing[3]={'a','.',0},adjacent[5]={'a','.','.','b',0};
 size_t n=dnsEncodeName(empty,NULL);
 /*@ assert empty_measure: n==0; */
 n=dnsEncodeName(empty,box.dest);
 /*@ assert empty_encode: n==0 && !\initialized(&box.dest[0]); */
 n=dnsEncodeName(dot,box.dest);
 /*@ assert dot_rejected: n==0 && !\initialized(&box.dest[0]); */
 n=dnsEncodeName(one,NULL);
 /*@ assert one_measure: n==3; */
 n=dnsEncodeName(one,box.dest);
 /*@ assert one_encode: n==3 && box.dest[0]==1 && box.dest[1]=='a' && box.dest[2]==0; */
 /*@ assert one_initialized: \initialized(box.dest+(0..2)); */
 n=dnsEncodeName(two,box.dest);
 /*@ assert two_labels: n==5 && box.dest[0]==1 && box.dest[1]=='a' && box.dest[2]==1 && box.dest[3]=='b' && box.dest[4]==0; */
 n=dnsEncodeName(trailing,box.dest);
 /*@ assert trailing_rejected: n==0; */
 n=dnsEncodeName(adjacent,box.dest);
 /*@ assert adjacent_rejected: n==0; */
 char boundary[65];uint_t i;
 /*@ loop unroll 70;
     loop invariant 0<=i<=64;
     loop invariant \forall integer k; 0<=k<i ==> boundary[k]=='a';
     loop invariant \initialized(boundary+(0..i-1));
     loop assigns i,boundary[0..63];loop variant 64-i;
 */
 for(i=0;i<64;i++)boundary[i]='a';boundary[64]=0;boundary[63]=0;
 n=dnsEncodeName(boundary,box.dest);
 /*@ assert maximum_label: n==65 && box.dest[0]==63 && box.dest[64]==0; */
 /*@ assert maximum_initialized: \initialized(box.dest+(0..64)); */
 boundary[63]='a';
 n=dnsEncodeName(boundary,box.dest);
 /*@ assert oversized_rejected: n==0; */
 /*@ assert oversized_payload_written: box.dest[64]=='a'; */
 /*@ assert source_preserved: boundary[0]=='a' && boundary[63]=='a' && boundary[64]==0; */
 /*@ assert tail_preserved: box.dest[69]==123; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
}
