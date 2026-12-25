#include "coap/coap_option.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(coapOptionList)/sizeof(coapOptionList[0])==19,"Reviewed option table");
void proofEvaGeneratedEntry(void) {
 uint16_t number=Frama_C_interval(0,65535);
 const CoapOptionParameters *result=coapGetOptionParameters(number);
 /*@ assert returned_storage: result==\null || \valid_read(result); */
 /*@ assert returned_number_initialized: result!=\null ==> \initialized(&result->number); */
 /*@ assert exact_absence: (result==\null) <==> (\forall integer k;0<=k<19 ==> coapOptionList[k].number!=number); */
 /*@ assert first_match: result!=\null ==> (\exists integer k;0<=k<19 && result==&coapOptionList[k] && coapOptionList[k].number==number && (\forall integer j;0<=j<k ==> coapOptionList[j].number!=number)); */
 result=coapGetOptionParameters(COAP_OPT_IF_MATCH);
 /*@ assert option_0: result==&coapOptionList[0]; */
 result=coapGetOptionParameters(COAP_OPT_URI_HOST);
 /*@ assert option_1: result==&coapOptionList[1]; */
 result=coapGetOptionParameters(COAP_OPT_ETAG);
 /*@ assert option_2: result==&coapOptionList[2]; */
 result=coapGetOptionParameters(COAP_OPT_IF_NONE_MATCH);
 /*@ assert option_3: result==&coapOptionList[3]; */
 result=coapGetOptionParameters(COAP_OPT_OBSERVE);
 /*@ assert option_4: result==&coapOptionList[4]; */
 result=coapGetOptionParameters(COAP_OPT_URI_PORT);
 /*@ assert option_5: result==&coapOptionList[5]; */
 result=coapGetOptionParameters(COAP_OPT_LOCATION_PATH);
 /*@ assert option_6: result==&coapOptionList[6]; */
 result=coapGetOptionParameters(COAP_OPT_URI_PATH);
 /*@ assert option_7: result==&coapOptionList[7]; */
 result=coapGetOptionParameters(COAP_OPT_CONTENT_FORMAT);
 /*@ assert option_8: result==&coapOptionList[8]; */
 result=coapGetOptionParameters(COAP_OPT_MAX_AGE);
 /*@ assert option_9: result==&coapOptionList[9]; */
 result=coapGetOptionParameters(COAP_OPT_URI_QUERY);
 /*@ assert option_10: result==&coapOptionList[10]; */
 result=coapGetOptionParameters(COAP_OPT_ACCEPT);
 /*@ assert option_11: result==&coapOptionList[11]; */
 result=coapGetOptionParameters(COAP_OPT_LOCATION_QUERY);
 /*@ assert option_12: result==&coapOptionList[12]; */
 result=coapGetOptionParameters(COAP_OPT_BLOCK2);
 /*@ assert option_13: result==&coapOptionList[13]; */
 result=coapGetOptionParameters(COAP_OPT_BLOCK1);
 /*@ assert option_14: result==&coapOptionList[14]; */
 result=coapGetOptionParameters(COAP_OPT_SIZE2);
 /*@ assert option_15: result==&coapOptionList[15]; */
 result=coapGetOptionParameters(COAP_OPT_PROXY_URI);
 /*@ assert option_16: result==&coapOptionList[16]; */
 result=coapGetOptionParameters(COAP_OPT_PROXY_SCHEME);
 /*@ assert option_17: result==&coapOptionList[17]; */
 result=coapGetOptionParameters(COAP_OPT_SIZE1);
 /*@ assert option_18: result==&coapOptionList[18]; */
 result=coapGetOptionParameters(0);
 /*@ assert zero_absent: result==\null; */
 result=coapGetOptionParameters(UINT16_MAX);
 /*@ assert maximum_absent: result==\null; */
}
