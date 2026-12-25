#include "web_socket/web_socket_auth.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint8_t)==1,"Reviewed widths");
void proofEvaGeneratedEntry(void) {
 struct {uint32_t left;char dest[67];uint32_t right;} box;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 box.left=marker;box.right=marker;box.dest[66]='!';
 webSocketConvertArrayToHexString(NULL,0,box.dest);
 /*@ assert empty: box.dest[0]==0 && \initialized(&box.dest[0]); */
 uint8_t input[32];uint_t i;
 /*@ loop unroll 34;
     loop invariant 0<=i<=32;
     loop invariant \initialized(input+(0..i-1));
     loop assigns i,input[0..31],Frama_C_entropy_source;
     loop variant 32-i;
 */
 for(i=0;i<32;i++)input[i]=Frama_C_interval(0,255);
 webSocketConvertArrayToHexString(input,32,box.dest);
 /*@ assert initialized: \initialized(box.dest+(0..64)); */
 /*@ assert terminator: box.dest[64]==0; */
 /*@ assert alphabet: \forall integer k;0<=k<64 ==> ('0'<=box.dest[k]<='9') || ('a'<=box.dest[k]<='f'); */
 /*@ assert first_high: box.dest[0]==(input[0]/16<10?'0'+input[0]/16:'a'+input[0]/16-10); */
 /*@ assert last_low: box.dest[63]==(input[31]%16<10?'0'+input[31]%16:'a'+input[31]%16-10); */
 uint8_t edge[4]={0,15,16,255};webSocketConvertArrayToHexString(edge,4,box.dest);
 /*@ assert boundary_values: box.dest[0]=='0' && box.dest[1]=='0' && box.dest[2]=='0' && box.dest[3]=='f' && box.dest[4]=='1' && box.dest[5]=='0' && box.dest[6]=='f' && box.dest[7]=='f' && box.dest[8]==0; */
 webSocketConvertArrayToHexString(input+32,0,box.dest);
 /*@ assert one_past_empty: box.dest[0]==0; */
 /*@ assert source_preserved: edge[0]==0 && edge[1]==15 && edge[2]==16 && edge[3]==255; */
 /*@ assert tail_preserved: box.dest[66]=='!'; */
 /*@ assert left_preserved: box.left==marker; */
 /*@ assert right_preserved: box.right==marker; */
}
