#include "igmp/igmp_debug.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(size_t)==8 && sizeof(((IgmpParamName *)0)->value)==4,"Reviewed index/count/value widths");
void proofEvaGeneratedEntry(void) {
 uint_t value;int choice=Frama_C_interval(0,4);
 if(choice==0)value=Frama_C_unsigned_long_long_interval(0,6);
 else if(choice==1)value=7;
 else if(choice==2)value=8;
 else if(choice==3)value=9;
 else value=Frama_C_unsigned_long_long_interval(10,UINT32_MAX);
 IgmpParamName entries[3];char payload[1];
 entries[0].value=7;entries[1].value=7;entries[2].value=9;
 const char *name=payload+Frama_C_interval(0,1);entries[0].name=name;entries[2].name=NULL;
 const char *result=igmpGetParamName(value,entries,3);
 /*@ assert first_duplicate: value==7 ==> result==name; */
 /*@ assert matched_null: value==9 ==> result==\null; */
 /*@ assert fallback_storage: value!=7 && value!=9 ==> \valid_read(result+(0 .. 7)) && \initialized(result+(0 .. 7)); */
 /*@ assert fallback_text: value!=7 && value!=9 ==> (result[0]==85 && result[1]==110 && result[2]==107 && result[3]==110 && result[4]==111 && result[5]==119 && result[6]==110 && result[7]==0); */
 /*@ assert skipped_duplicate_name_unwritten: !\initialized(&entries[1].name); */
 /*@ assert payload_unwritten: !\initialized(&payload[0]); */
 result=igmpGetParamName(7,entries,3);
 /*@ assert exact_first_duplicate: result==name; */
 result=igmpGetParamName(9,entries,3);
 /*@ assert exact_matched_null: result==\null; */
 result=igmpGetParamName(256,entries,3);
 /*@ assert absent_key: result[0]==85 && result[1]==110 && result[2]==107 && result[3]==110 && result[4]==111 && result[5]==119 && result[6]==110 && result[7]==0; */
 result=igmpGetParamName(value,NULL,0);
 /*@ assert empty_null: result[0]==85 && result[1]==110 && result[2]==107 && result[3]==110 && result[4]==111 && result[5]==119 && result[6]==110 && result[7]==0; */
 result=igmpGetParamName(value,entries+3,0);
 /*@ assert empty_one_past: result[0]==85 && result[1]==110 && result[2]==107 && result[3]==110 && result[4]==111 && result[5]==119 && result[6]==110 && result[7]==0; */
 IgmpParamName unwritten;
 result=igmpGetParamName(value,&unwritten,0);
 /*@ assert empty_unwritten: result[0]==85 && result[1]==110 && result[2]==107 && result[3]==110 && result[4]==111 && result[5]==119 && result[6]==110 && result[7]==0; */
 /*@ assert unused_value_unwritten: !\initialized(&unwritten.value); */
 /*@ assert unused_name_unwritten: !\initialized(&unwritten.name); */
 IgmpParamName wide;wide.value=UINT32_MAX;wide.name=payload+1;
 result=igmpGetParamName(UINT32_MAX,&wide,1);
 /*@ assert full_width_key: result==payload+1; */
}
