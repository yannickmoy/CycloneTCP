#include "mibs/mib_common.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(uint_t)==4 && sizeof(size_t)==8,"Reviewed machine profile");
void proofEvaGeneratedEntry(void) {
 uint8_t oid[5];unsigned k;
 /*@ loop invariant 0<=k<=5;
     loop invariant \initialized(oid+(0..k-1));
     loop assigns k,oid[0..4],Frama_C_entropy_source;
     loop variant 5-k;
 */
 for(k=0;k<5;k++)oid[k]=(uint8_t)Frama_C_interval(0,255);
 {
  size_t pos=0;uint32_t value;error_t e=mibDecodeUnsigned32(oid,0,&pos,&value);
  /*@ assert bounds_0: 0<=pos<=0; */
  /*@ assert success_0: e==NO_ERROR ==> pos>0 && \initialized(&value); */
  /*@ assert initialized_0: \initialized(&value); */
  /*@ assert error_cursor_0: e!=NO_ERROR ==> pos==0; */
 }
 {
  size_t pos=0;uint32_t value;error_t e=mibDecodeUnsigned32(oid,1,&pos,&value);
  /*@ assert bounds_1: 0<=pos<=1; */
  /*@ assert success_1: e==NO_ERROR ==> pos>0 && \initialized(&value); */
  /*@ assert initialized_1: \initialized(&value); */
  /*@ assert error_cursor_1: e!=NO_ERROR ==> pos==0; */
 }
 {
  size_t pos=0;uint32_t value;error_t e=mibDecodeUnsigned32(oid,2,&pos,&value);
  /*@ assert bounds_2: 0<=pos<=2; */
  /*@ assert success_2: e==NO_ERROR ==> pos>0 && \initialized(&value); */
  /*@ assert initialized_2: \initialized(&value); */
  /*@ assert error_cursor_2: e!=NO_ERROR ==> pos==0; */
 }
 {
  size_t pos=0;uint32_t value;error_t e=mibDecodeUnsigned32(oid,3,&pos,&value);
  /*@ assert bounds_3: 0<=pos<=3; */
  /*@ assert success_3: e==NO_ERROR ==> pos>0 && \initialized(&value); */
  /*@ assert initialized_3: \initialized(&value); */
  /*@ assert error_cursor_3: e!=NO_ERROR ==> pos==0; */
 }
 {
  size_t pos=0;uint32_t value;error_t e=mibDecodeUnsigned32(oid,4,&pos,&value);
  /*@ assert bounds_4: 0<=pos<=4; */
  /*@ assert success_4: e==NO_ERROR ==> pos>0 && \initialized(&value); */
  /*@ assert initialized_4: \initialized(&value); */
  /*@ assert error_cursor_4: e!=NO_ERROR ==> pos==0; */
 }
 {
  size_t pos=0;uint32_t value;error_t e=mibDecodeUnsigned32(oid,5,&pos,&value);
  /*@ assert bounds_5: 0<=pos<=5; */
  /*@ assert success_5: e==NO_ERROR ==> pos>0 && \initialized(&value); */
  /*@ assert initialized_5: \initialized(&value); */
  /*@ assert error_cursor_5: e!=NO_ERROR ==> pos==0; */
 }
 uint32_t value;size_t pos=SIZE_MAX;error_t e=mibDecodeUnsigned32(NULL,0,&pos,&value);
 /*@ assert empty: e==ERROR_INSTANCE_NOT_FOUND && pos==SIZE_MAX; */
 const size_t readonly=0;uint8_t malformed[1]={128};
 e=mibDecodeUnsigned32(malformed,1,(size_t *)&readonly,&value);
 /*@ assert leading_error: e==ERROR_INVALID_SYNTAX && readonly==0; */
 uint8_t overflow[5]={144,128,128,128,0};
 e=mibDecodeUnsigned32(overflow,5,(size_t *)&readonly,&value);
 /*@ assert overflow_error: e==ERROR_INVALID_SYNTAX && readonly==0; */
 uint8_t zero[1]={0};pos=0;
 e=mibDecodeUnsigned32(zero,1,&pos,&value);
 /*@ assert zero: e==NO_ERROR && pos==1 && value==0; */
}
