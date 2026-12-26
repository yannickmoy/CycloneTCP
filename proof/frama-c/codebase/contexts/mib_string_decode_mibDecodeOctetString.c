#include "mibs/mib_common.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(uint_t)==4 && sizeof(size_t)==8,"Reviewed integer profile");
void proofEvaGeneratedEntry(void) {
 uint8_t x=(uint8_t)Frama_C_interval(0,127), y=(uint8_t)Frama_C_interval(0,127);
 { uint8_t oid[]={1,2};uint8_t out[5]={91,92,93,94,95};size_t pos=0,len=99;error_t e=mibDecodeOctetString(oid,sizeof oid,&pos,out,0,&len,1);
 /*@ assert cursor_0: pos<=sizeof(oid); */
 /*@ assert tail_0: out[4]==95; */
 /*@ assert output_length_0: e==NO_ERROR ==> len<=0; */
 /*@ assert untouched_error_length_0: e!=NO_ERROR ==> len==99; */
 }
 { uint8_t oid[]={1,2};uint8_t out[5]={91,92,93,94,95};size_t pos=0,len=99;error_t e=mibDecodeOctetString(oid,sizeof oid,&pos,out,1,&len,1);
 /*@ assert cursor_1: pos<=sizeof(oid); */
 /*@ assert tail_1: out[4]==95; */
 /*@ assert output_length_1: e==NO_ERROR ==> len<=1; */
 /*@ assert untouched_error_length_1: e!=NO_ERROR ==> len==99; */
 }
 { uint8_t oid[]={x,y};uint8_t out[5]={91,92,93,94,95};size_t pos=0,len=99;error_t e=mibDecodeOctetString(oid,sizeof oid,&pos,out,2,&len,1);
 /*@ assert cursor_2: pos<=sizeof(oid); */
 /*@ assert tail_2: out[4]==95; */
 /*@ assert output_length_2: e==NO_ERROR ==> len<=2; */
 /*@ assert untouched_error_length_2: e!=NO_ERROR ==> len==99; */
 }
 { uint8_t oid[]={0};uint8_t out[5]={91,92,93,94,95};size_t pos=0,len=99;error_t e=mibDecodeOctetString(oid,sizeof oid,&pos,out,0,&len,0);
 /*@ assert cursor_3: pos<=sizeof(oid); */
 /*@ assert tail_3: out[4]==95; */
 /*@ assert output_length_3: e==NO_ERROR ==> len<=0; */
 /*@ assert untouched_error_length_3: e!=NO_ERROR ==> len==99; */
 }
 { uint8_t oid[]={1,x};uint8_t out[5]={91,92,93,94,95};size_t pos=0,len=99;error_t e=mibDecodeOctetString(oid,sizeof oid,&pos,out,1,&len,0);
 /*@ assert cursor_4: pos<=sizeof(oid); */
 /*@ assert tail_4: out[4]==95; */
 /*@ assert output_length_4: e==NO_ERROR ==> len<=1; */
 /*@ assert untouched_error_length_4: e!=NO_ERROR ==> len==99; */
 }
 { uint8_t oid[]={2,x,y};uint8_t out[5]={91,92,93,94,95};size_t pos=0,len=99;error_t e=mibDecodeOctetString(oid,sizeof oid,&pos,out,2,&len,0);
 /*@ assert cursor_5: pos<=sizeof(oid); */
 /*@ assert tail_5: out[4]==95; */
 /*@ assert output_length_5: e==NO_ERROR ==> len<=2; */
 /*@ assert untouched_error_length_5: e!=NO_ERROR ==> len==99; */
 }
 { uint8_t oid[]={3,x,y};uint8_t out[5]={91,92,93,94,95};size_t pos=0,len=99;error_t e=mibDecodeOctetString(oid,sizeof oid,&pos,out,3,&len,0);
 /*@ assert cursor_6: pos<=sizeof(oid); */
 /*@ assert tail_6: out[4]==95; */
 /*@ assert output_length_6: e==NO_ERROR ==> len<=3; */
 /*@ assert untouched_error_length_6: e!=NO_ERROR ==> len==99; */
 }
 { uint8_t oid[]={128};uint8_t out[5]={91,92,93,94,95};size_t pos=0,len=99;error_t e=mibDecodeOctetString(oid,sizeof oid,&pos,out,0,&len,0);
 /*@ assert cursor_7: pos<=sizeof(oid); */
 /*@ assert tail_7: out[4]==95; */
 /*@ assert output_length_7: e==NO_ERROR ==> len<=0; */
 /*@ assert untouched_error_length_7: e!=NO_ERROR ==> len==99; */
 }
 { uint8_t oid[]={1,130,0};uint8_t out[5]={91,92,93,94,95};size_t pos=0,len=99;error_t e=mibDecodeOctetString(oid,sizeof oid,&pos,out,1,&len,0);
 /*@ assert cursor_8: pos<=sizeof(oid); */
 /*@ assert tail_8: out[4]==95; */
 /*@ assert output_length_8: e==NO_ERROR ==> len<=1; */
 /*@ assert untouched_error_length_8: e!=NO_ERROR ==> len==99; */
 }
 { uint8_t oid[]={1,129};uint8_t out[5]={91,92,93,94,95};size_t pos=0,len=99;error_t e=mibDecodeOctetString(oid,sizeof oid,&pos,out,1,&len,0);
 /*@ assert cursor_9: pos<=sizeof(oid); */
 /*@ assert tail_9: out[4]==95; */
 /*@ assert output_length_9: e==NO_ERROR ==> len<=1; */
 /*@ assert untouched_error_length_9: e!=NO_ERROR ==> len==99; */
 }
 { uint8_t oid[]={143,255,255,255,127};uint8_t out[5]={91,92,93,94,95};size_t pos=0,len=99;error_t e=mibDecodeOctetString(oid,sizeof oid,&pos,out,0,&len,0);
 /*@ assert cursor_10: pos<=sizeof(oid); */
 /*@ assert tail_10: out[4]==95; */
 /*@ assert output_length_10: e==NO_ERROR ==> len<=0; */
 /*@ assert untouched_error_length_10: e!=NO_ERROR ==> len==99; */
 }
 { static const size_t p=SIZE_MAX; size_t len;error_t e=mibDecodeOctetString(NULL,0,(size_t *)&p,NULL,SIZE_MAX,&len,-1); /*@ assert empty: e==NO_ERROR && len==0 && p==SIZE_MAX; */ }
 { uint8_t oid[]={2,65,66};uint8_t out[2];size_t pos=0,len;error_t e=mibDecodeOctetString(oid,3,&pos,out,2,&len,0); /*@ assert fresh_success: e==NO_ERROR && pos==3 && len==2 && out[0]==65 && out[1]==66; */ }
 { static const uint8_t oid[]={128};static const size_t pos=0;error_t e=mibDecodeOctetString(oid,1,(size_t *)&pos,NULL,SIZE_MAX,NULL,0); /*@ assert readonly_malformed: e==ERROR_INVALID_SYNTAX && pos==0; */ }
}
