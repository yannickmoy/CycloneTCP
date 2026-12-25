#include "lldp/lldp_tlv.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(LldpTlvHeader)==2 && LLDP_MAX_LLDPDU_SIZE>=6,"Reviewed wire header/storage layout");
void proofEvaGeneratedEntry(void){
 uint8_t first=(uint8_t)Frama_C_interval(0,255),second=(uint8_t)Frama_C_interval(0,255);
 { LldpDataUnit du;LldpTlv tlv;
 du.data[0]=first;du.data[1]=second;du.length=0;du.pos=0;
 error_t e=lldpGetNextTlv(&du,&tlv);
 /*@ assert bounds_0: du.pos<=0; */
 /*@ assert initialized_0: \initialized(&tlv.pos) && \initialized(&tlv.type) && \initialized(&tlv.length) && \initialized(&tlv.value); */
 /*@ assert success_0: e==NO_ERROR ==> tlv.pos==0 && 1<=tlv.type<=127 && tlv.length<=511 && tlv.value==du.data+2 && du.pos==2+tlv.length; */
 /*@ assert error_0: e!=NO_ERROR ==> du.pos==0 && tlv.pos==0 && tlv.type==0 && tlv.length==0 && tlv.value==\null; */
 }
 { LldpDataUnit du;LldpTlv tlv;
 du.data[0]=first;du.data[1]=second;du.length=1;du.pos=0;
 error_t e=lldpGetNextTlv(&du,&tlv);
 /*@ assert bounds_1: du.pos<=1; */
 /*@ assert initialized_1: \initialized(&tlv.pos) && \initialized(&tlv.type) && \initialized(&tlv.length) && \initialized(&tlv.value); */
 /*@ assert success_1: e==NO_ERROR ==> tlv.pos==0 && 1<=tlv.type<=127 && tlv.length<=511 && tlv.value==du.data+2 && du.pos==2+tlv.length; */
 /*@ assert error_1: e!=NO_ERROR ==> du.pos==0 && tlv.pos==0 && tlv.type==0 && tlv.length==0 && tlv.value==\null; */
 }
 { LldpDataUnit du;LldpTlv tlv;
 du.data[0]=first;du.data[1]=second;du.length=2;du.pos=0;
 error_t e=lldpGetNextTlv(&du,&tlv);
 /*@ assert bounds_2: du.pos<=2; */
 /*@ assert initialized_2: \initialized(&tlv.pos) && \initialized(&tlv.type) && \initialized(&tlv.length) && \initialized(&tlv.value); */
 /*@ assert success_2: e==NO_ERROR ==> tlv.pos==0 && 1<=tlv.type<=127 && tlv.length<=511 && tlv.value==du.data+2 && du.pos==2+tlv.length; */
 /*@ assert error_2: e!=NO_ERROR ==> du.pos==0 && tlv.pos==0 && tlv.type==0 && tlv.length==0 && tlv.value==\null; */
 }
 { LldpDataUnit du;LldpTlv tlv;
 du.data[0]=first;du.data[1]=second;du.length=3;du.pos=0;
 error_t e=lldpGetNextTlv(&du,&tlv);
 /*@ assert bounds_3: du.pos<=3; */
 /*@ assert initialized_3: \initialized(&tlv.pos) && \initialized(&tlv.type) && \initialized(&tlv.length) && \initialized(&tlv.value); */
 /*@ assert success_3: e==NO_ERROR ==> tlv.pos==0 && 1<=tlv.type<=127 && tlv.length<=511 && tlv.value==du.data+2 && du.pos==2+tlv.length; */
 /*@ assert error_3: e!=NO_ERROR ==> du.pos==0 && tlv.pos==0 && tlv.type==0 && tlv.length==0 && tlv.value==\null; */
 }
 { LldpDataUnit du;LldpTlv tlv;
 du.data[0]=first;du.data[1]=second;du.length=4;du.pos=0;
 error_t e=lldpGetNextTlv(&du,&tlv);
 /*@ assert bounds_4: du.pos<=4; */
 /*@ assert initialized_4: \initialized(&tlv.pos) && \initialized(&tlv.type) && \initialized(&tlv.length) && \initialized(&tlv.value); */
 /*@ assert success_4: e==NO_ERROR ==> tlv.pos==0 && 1<=tlv.type<=127 && tlv.length<=511 && tlv.value==du.data+2 && du.pos==2+tlv.length; */
 /*@ assert error_4: e!=NO_ERROR ==> du.pos==0 && tlv.pos==0 && tlv.type==0 && tlv.length==0 && tlv.value==\null; */
 }
 { LldpDataUnit du;LldpTlv tlv;
 du.data[0]=first;du.data[1]=second;du.length=5;du.pos=0;
 error_t e=lldpGetNextTlv(&du,&tlv);
 /*@ assert bounds_5: du.pos<=5; */
 /*@ assert initialized_5: \initialized(&tlv.pos) && \initialized(&tlv.type) && \initialized(&tlv.length) && \initialized(&tlv.value); */
 /*@ assert success_5: e==NO_ERROR ==> tlv.pos==0 && 1<=tlv.type<=127 && tlv.length<=511 && tlv.value==du.data+2 && du.pos==2+tlv.length; */
 /*@ assert error_5: e!=NO_ERROR ==> du.pos==0 && tlv.pos==0 && tlv.type==0 && tlv.length==0 && tlv.value==\null; */
 }
 { LldpDataUnit du;LldpTlv tlv;
 du.data[0]=first;du.data[1]=second;du.length=6;du.pos=0;
 error_t e=lldpGetNextTlv(&du,&tlv);
 /*@ assert bounds_6: du.pos<=6; */
 /*@ assert initialized_6: \initialized(&tlv.pos) && \initialized(&tlv.type) && \initialized(&tlv.length) && \initialized(&tlv.value); */
 /*@ assert success_6: e==NO_ERROR ==> tlv.pos==0 && 1<=tlv.type<=127 && tlv.length<=511 && tlv.value==du.data+2 && du.pos==2+tlv.length; */
 /*@ assert error_6: e!=NO_ERROR ==> du.pos==0 && tlv.pos==0 && tlv.type==0 && tlv.length==0 && tlv.value==\null; */
 }
 { const LldpDataUnit du={.length=0,.pos=SIZE_MAX};LldpTlv tlv;
 error_t e=lldpGetNextTlv((LldpDataUnit *)&du,&tlv);
 /*@ assert readonly_eof: e==ERROR_END_OF_STREAM && tlv.pos==SIZE_MAX && tlv.type==0 && tlv.length==0 && tlv.value==\null && du.pos==SIZE_MAX; */
 }
}
