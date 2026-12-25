#include "core/net_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(NET_MAX_LINK_CHANGE_CALLBACKS==6 && sizeof(systime_t)==4,"Reviewed six-slot and uint32 time profile");
static unsigned calls;
static void first(NetInterface *interface,bool_t state,void *param) {(void)interface;(void)state;(void)param;calls++;}
static void second(NetInterface *interface,bool_t state,void *param) {(void)interface;(void)state;(void)param;calls++;}
void proofEvaGeneratedEntry(void) {
 NetContext context;NetInterface interfaces[2];char payload[2];
 unsigned choice=Frama_C_interval(0,3);
 NetInterface *selected=choice==0?NULL:choice==1?interfaces:choice==2?interfaces+1:interfaces+2;
 void *param; if(choice==0)param=NULL;else if(choice==1)param=payload;else if(choice==2)param=payload+1;else param=payload+2;
 systime_t period=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 calls=0;context.linkChangeCallbacks[0].callback=NULL;
 error_t result=netAttachLinkChangeCallback(&context,NULL,NULL,NULL);
 /*@ assert null_insert: result==NO_ERROR && context.linkChangeCallbacks[0].callback==\null && context.linkChangeCallbacks[0].param==\null; */
 /*@ assert null_initializes: \initialized(&context.linkChangeCallbacks[0].param); */
 /*@ assert suffix_unwritten: !\initialized(&context.linkChangeCallbacks[1].callback); */
 result=netAttachLinkChangeCallback(&context,selected,first,param);
 /*@ assert reused_free: result==NO_ERROR && context.linkChangeCallbacks[0].callback==first && context.linkChangeCallbacks[0].param==param; */
 /*@ assert exact_field: context.linkChangeCallbacks[0].interface==selected; */
 context.linkChangeCallbacks[0].callback=first;
 context.linkChangeCallbacks[1].callback=first;
 context.linkChangeCallbacks[2].callback=first;
 context.linkChangeCallbacks[3].callback=first;
 context.linkChangeCallbacks[4].callback=first;
 context.linkChangeCallbacks[5].callback=first;
 result=netAttachLinkChangeCallback(&context,selected,second,param);
 /*@ assert full: result==ERROR_OUT_OF_RESOURCES; */
 /*@ assert full_preserved: \forall integer k; 0<=k<6 ==> context.linkChangeCallbacks[k].callback==first; */
 /*@ assert full_payload_unread: !\initialized(&context.linkChangeCallbacks[1].param); */
 context.linkChangeCallbacks[2].callback=NULL;context.linkChangeCallbacks[5].callback=NULL;
 result=netAttachLinkChangeCallback(&context,selected,second,param);
 /*@ assert earliest: result==NO_ERROR && context.linkChangeCallbacks[2].callback==second && context.linkChangeCallbacks[2].param==param; */
 /*@ assert later_free: context.linkChangeCallbacks[5].callback==\null && !\initialized(&context.linkChangeCallbacks[5].param); */
 result=netAttachLinkChangeCallback(&context,selected,first,NULL);
 /*@ assert final_slot: result==NO_ERROR && context.linkChangeCallbacks[5].callback==first && context.linkChangeCallbacks[5].param==\null; */
 /*@ assert never_called: calls==0; */
 /*@ assert unrelated_unwritten: !\initialized(&context.numInterfaces); */
}
