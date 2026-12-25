#include "http/http_common.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(int_t)==4 && sizeof(size_t)==8 && INT32_MAX==2147483647,"Reviewed index and size profile");
void proofEvaGeneratedEntry(void) {
 uint8_t original[4],input[4];
 original[0]=Frama_C_interval(0,255);input[0]=original[0];
 original[1]=Frama_C_interval(0,255);input[1]=original[1];
 original[2]=Frama_C_interval(0,255);input[2]=original[2];
 original[3]=Frama_C_interval(0,255);input[3]=original[3];
 struct {char_t before;char_t output[9];char_t after;} guard;guard.before=37;guard.after=99;
 httpEncodeHexString(input,0,guard.output);
 /*@ assert separate_exact_0: \forall integer k;0<=k<0 ==> guard.output[2*k]==httpHexDigit((original[k]>>4)&15) && guard.output[2*k+1]==httpHexDigit(original[k]&15); */
 /*@ assert separate_terminated_0: guard.output[0]==0; */
 /*@ assert guards_0: guard.before==37 && guard.after==99; */
 /*@ assert input_preserved_0: input[0]==original[0] && input[1]==original[1] && input[2]==original[2] && input[3]==original[3]; */
 /*@ assert tail_unwritten_0: !\initialized(&guard.output[1]); */
 httpEncodeHexString(input,1,guard.output);
 /*@ assert separate_exact_1: \forall integer k;0<=k<1 ==> guard.output[2*k]==httpHexDigit((original[k]>>4)&15) && guard.output[2*k+1]==httpHexDigit(original[k]&15); */
 /*@ assert separate_terminated_1: guard.output[2]==0; */
 /*@ assert guards_1: guard.before==37 && guard.after==99; */
 /*@ assert input_preserved_1: input[0]==original[0] && input[1]==original[1] && input[2]==original[2] && input[3]==original[3]; */
 /*@ assert tail_unwritten_1: !\initialized(&guard.output[3]); */
 httpEncodeHexString(input,2,guard.output);
 /*@ assert separate_exact_2: \forall integer k;0<=k<2 ==> guard.output[2*k]==httpHexDigit((original[k]>>4)&15) && guard.output[2*k+1]==httpHexDigit(original[k]&15); */
 /*@ assert separate_terminated_2: guard.output[4]==0; */
 /*@ assert guards_2: guard.before==37 && guard.after==99; */
 /*@ assert input_preserved_2: input[0]==original[0] && input[1]==original[1] && input[2]==original[2] && input[3]==original[3]; */
 /*@ assert tail_unwritten_2: !\initialized(&guard.output[5]); */
 httpEncodeHexString(input,3,guard.output);
 /*@ assert separate_exact_3: \forall integer k;0<=k<3 ==> guard.output[2*k]==httpHexDigit((original[k]>>4)&15) && guard.output[2*k+1]==httpHexDigit(original[k]&15); */
 /*@ assert separate_terminated_3: guard.output[6]==0; */
 /*@ assert guards_3: guard.before==37 && guard.after==99; */
 /*@ assert input_preserved_3: input[0]==original[0] && input[1]==original[1] && input[2]==original[2] && input[3]==original[3]; */
 /*@ assert tail_unwritten_3: !\initialized(&guard.output[7]); */
 httpEncodeHexString(input,4,guard.output);
 /*@ assert separate_exact_4: \forall integer k;0<=k<4 ==> guard.output[2*k]==httpHexDigit((original[k]>>4)&15) && guard.output[2*k+1]==httpHexDigit(original[k]&15); */
 /*@ assert separate_terminated_4: guard.output[8]==0; */
 /*@ assert guards_4: guard.before==37 && guard.after==99; */
 /*@ assert input_preserved_4: input[0]==original[0] && input[1]==original[1] && input[2]==original[2] && input[3]==original[3]; */
 struct {uint8_t before;uint8_t buffer[9];uint8_t after;} shared;shared.before=17;shared.after=29;
 shared.buffer[0]=original[0];shared.buffer[1]=original[1];shared.buffer[2]=original[2];shared.buffer[3]=original[3];
 httpEncodeHexString(shared.buffer,0,(char_t *)shared.buffer);
 /*@ assert inplace_exact_0: \forall integer k;0<=k<0 ==> shared.buffer[2*k]==httpHexDigit((original[k]>>4)&15) && shared.buffer[2*k+1]==httpHexDigit(original[k]&15); */
 /*@ assert inplace_terminated_0: shared.buffer[0]==0 && shared.before==17 && shared.after==29; */
 shared.buffer[0]=original[0];shared.buffer[1]=original[1];shared.buffer[2]=original[2];shared.buffer[3]=original[3];
 httpEncodeHexString(shared.buffer,1,(char_t *)shared.buffer);
 /*@ assert inplace_exact_1: \forall integer k;0<=k<1 ==> shared.buffer[2*k]==httpHexDigit((original[k]>>4)&15) && shared.buffer[2*k+1]==httpHexDigit(original[k]&15); */
 /*@ assert inplace_terminated_1: shared.buffer[2]==0 && shared.before==17 && shared.after==29; */
 shared.buffer[0]=original[0];shared.buffer[1]=original[1];shared.buffer[2]=original[2];shared.buffer[3]=original[3];
 httpEncodeHexString(shared.buffer,2,(char_t *)shared.buffer);
 /*@ assert inplace_exact_2: \forall integer k;0<=k<2 ==> shared.buffer[2*k]==httpHexDigit((original[k]>>4)&15) && shared.buffer[2*k+1]==httpHexDigit(original[k]&15); */
 /*@ assert inplace_terminated_2: shared.buffer[4]==0 && shared.before==17 && shared.after==29; */
 shared.buffer[0]=original[0];shared.buffer[1]=original[1];shared.buffer[2]=original[2];shared.buffer[3]=original[3];
 httpEncodeHexString(shared.buffer,3,(char_t *)shared.buffer);
 /*@ assert inplace_exact_3: \forall integer k;0<=k<3 ==> shared.buffer[2*k]==httpHexDigit((original[k]>>4)&15) && shared.buffer[2*k+1]==httpHexDigit(original[k]&15); */
 /*@ assert inplace_terminated_3: shared.buffer[6]==0 && shared.before==17 && shared.after==29; */
 shared.buffer[0]=original[0];shared.buffer[1]=original[1];shared.buffer[2]=original[2];shared.buffer[3]=original[3];
 httpEncodeHexString(shared.buffer,4,(char_t *)shared.buffer);
 /*@ assert inplace_exact_4: \forall integer k;0<=k<4 ==> shared.buffer[2*k]==httpHexDigit((original[k]>>4)&15) && shared.buffer[2*k+1]==httpHexDigit(original[k]&15); */
 /*@ assert inplace_terminated_4: shared.buffer[8]==0 && shared.before==17 && shared.after==29; */
 httpEncodeHexString(NULL,0,guard.output);
 /*@ assert empty_null: guard.output[0]==0; */
 httpEncodeHexString(input+4,0,guard.output);
 /*@ assert empty_one_past: guard.output[0]==0; */
 uint8_t behind[9];behind[1]=0xab;behind[2]=0xcd;behind[3]=0xef;
 httpEncodeHexString(behind+1,3,(char_t *)behind);
 /*@ assert left_overlap_observed: behind[0]=='6' && behind[1]=='b' && behind[2]=='c' && behind[3]=='d' && behind[4]=='e' && behind[5]=='f' && behind[6]==0; */
 uint8_t short_input[2];char_t short_output[3];short_input[0]=0xff;
 httpEncodeHexString(short_input,1,short_output);
 /*@ assert short_exact: short_output[0]=='f' && short_output[1]=='f' && short_output[2]==0; */
 /*@ assert unused_input_unwritten: !\initialized(&short_input[1]); */
}
