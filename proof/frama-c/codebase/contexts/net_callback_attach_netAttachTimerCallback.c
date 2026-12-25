#include "core/net_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(NET_MAX_TIMER_CALLBACKS==6 && sizeof(systime_t)==4,"Reviewed six-slot and uint32 time profile");
static unsigned calls;
static void first(void *param) {(void)param;calls++;}
static void second(void *param) {(void)param;calls++;}
void proofEvaGeneratedEntry(void) {
 NetContext context;NetInterface interfaces[2];char payload[2];
 unsigned choice=Frama_C_interval(0,3);
 NetInterface *selected=choice==0?NULL:choice==1?interfaces:choice==2?interfaces+1:interfaces+2;
 void *param; if(choice==0)param=NULL;else if(choice==1)param=payload;else if(choice==2)param=payload+1;else param=payload+2;
 systime_t period=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 calls=0;context.timerCallbacks[0].callback=NULL;
 error_t result=netAttachTimerCallback(&context,period,NULL,NULL);
 /*@ assert null_insert: result==NO_ERROR && context.timerCallbacks[0].callback==\null && context.timerCallbacks[0].param==\null; */
 /*@ assert null_initializes: \initialized(&context.timerCallbacks[0].param); */
 /*@ assert suffix_unwritten: !\initialized(&context.timerCallbacks[1].callback); */
 result=netAttachTimerCallback(&context,period,first,param);
 /*@ assert reused_free: result==NO_ERROR && context.timerCallbacks[0].callback==first && context.timerCallbacks[0].param==param; */
 /*@ assert exact_field: context.timerCallbacks[0].timerValue==0 && context.timerCallbacks[0].timerPeriod==period; */
 context.timerCallbacks[0].callback=first;
 context.timerCallbacks[1].callback=first;
 context.timerCallbacks[2].callback=first;
 context.timerCallbacks[3].callback=first;
 context.timerCallbacks[4].callback=first;
 context.timerCallbacks[5].callback=first;
 result=netAttachTimerCallback(&context,period,second,param);
 /*@ assert full: result==ERROR_OUT_OF_RESOURCES; */
 /*@ assert full_preserved: \forall integer k; 0<=k<6 ==> context.timerCallbacks[k].callback==first; */
 /*@ assert full_payload_unread: !\initialized(&context.timerCallbacks[1].param); */
 context.timerCallbacks[2].callback=NULL;context.timerCallbacks[5].callback=NULL;
 result=netAttachTimerCallback(&context,period,second,param);
 /*@ assert earliest: result==NO_ERROR && context.timerCallbacks[2].callback==second && context.timerCallbacks[2].param==param; */
 /*@ assert later_free: context.timerCallbacks[5].callback==\null && !\initialized(&context.timerCallbacks[5].param); */
 result=netAttachTimerCallback(&context,period,first,NULL);
 /*@ assert final_slot: result==NO_ERROR && context.timerCallbacks[5].callback==first && context.timerCallbacks[5].param==\null; */
 /*@ assert never_called: calls==0; */
 /*@ assert unrelated_unwritten: !\initialized(&context.numInterfaces); */
}
