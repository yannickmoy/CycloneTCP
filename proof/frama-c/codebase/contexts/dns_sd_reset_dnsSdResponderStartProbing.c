#include "dns_sd/dns_sd_responder.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0,"Full count domain");
void proofEvaGeneratedEntry(void) {
 DnsSdResponderContext context;DnsSdResponderService services[4];
 error_t result;
 result=dnsSdResponderStartProbing(NULL);/*@ assert absent: result==ERROR_INVALID_PARAMETER; */
 context.numServices=0;result=dnsSdResponderStartProbing(&context);/*@ assert success: result==NO_ERROR; */
 /*@ assert pointer_unread: !\initialized(&context.services); */
 context.services=NULL;result=dnsSdResponderStartProbing(&context);/*@ assert success: result==NO_ERROR; */
 context.services=services+4;result=dnsSdResponderStartProbing(&context);/*@ assert success: result==NO_ERROR; */
 context.services=services;context.numServices=1;result=dnsSdResponderStartProbing(&context);/*@ assert success: result==NO_ERROR; */
 /*@ assert one: services[0].state==MDNS_STATE_INIT; */
 /*@ assert initialized: \initialized(&services[0].state); */
 /*@ assert untouched_suffix: !\initialized(&services[1].state); */
 /*@ assert names_unread: !\initialized(&services[0].instanceName[0]); */
 uint_t count=Frama_C_interval(0,4);MdnsState marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 services[0].state=marker;services[1].state=marker;services[2].state=marker;services[3].state=marker;
 context.numServices=count;
 if(count==0){result=dnsSdResponderStartProbing(&context);}
 else if(count==1){result=dnsSdResponderStartProbing(&context);}
 else if(count==2){result=dnsSdResponderStartProbing(&context);}
 else if(count==3){result=dnsSdResponderStartProbing(&context);}
 else{result=dnsSdResponderStartProbing(&context);}
 /*@ assert success: result==NO_ERROR; */
 /*@ assert exact: \forall integer k;0<=k<4 ==> services[k].state==(k<count?MDNS_STATE_INIT:marker); */
 /*@ assert metadata: context.numServices==count && context.services==services; */
 /*@ assert running_unread: !\initialized(&context.running); */
 /*@ assert callback_unread: !\initialized(&context.stateChangeEvent); */
 /*@ assert service_context_unread: !\initialized(&services[0].context); */
}
