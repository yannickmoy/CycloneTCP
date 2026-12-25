#include "dns_sd/dns_sd_responder.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0,"Full count domain");
void proofEvaGeneratedEntry(void) {
 DnsSdResponderContext context;DnsSdResponderService services[4];
 
 dnsSdResponderLinkChangeEvent(NULL);
 context.numServices=0;dnsSdResponderLinkChangeEvent(&context);
 /*@ assert pointer_unread: !\initialized(&context.services); */
 context.services=NULL;dnsSdResponderLinkChangeEvent(&context);
 context.services=services+4;dnsSdResponderLinkChangeEvent(&context);
 context.services=services;context.numServices=1;dnsSdResponderLinkChangeEvent(&context);
 /*@ assert one: services[0].state==MDNS_STATE_INIT; */
 /*@ assert initialized: \initialized(&services[0].state); */
 /*@ assert untouched_suffix: !\initialized(&services[1].state); */
 /*@ assert names_unread: !\initialized(&services[0].instanceName[0]); */
 uint_t count=Frama_C_interval(0,4);MdnsState marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 services[0].state=marker;services[1].state=marker;services[2].state=marker;services[3].state=marker;
 context.numServices=count;
 if(count==0){dnsSdResponderLinkChangeEvent(&context);}
 else if(count==1){dnsSdResponderLinkChangeEvent(&context);}
 else if(count==2){dnsSdResponderLinkChangeEvent(&context);}
 else if(count==3){dnsSdResponderLinkChangeEvent(&context);}
 else{dnsSdResponderLinkChangeEvent(&context);}
 
 /*@ assert exact: \forall integer k;0<=k<4 ==> services[k].state==(k<count?MDNS_STATE_INIT:marker); */
 /*@ assert metadata: context.numServices==count && context.services==services; */
 /*@ assert running_unread: !\initialized(&context.running); */
 /*@ assert callback_unread: !\initialized(&context.stateChangeEvent); */
 /*@ assert service_context_unread: !\initialized(&services[0].context); */
}
