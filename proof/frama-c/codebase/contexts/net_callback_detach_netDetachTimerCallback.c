#include "core/net_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(NET_MAX_TIMER_CALLBACKS==6,"Reviewed six-slot callback table");
extern void first(void *);
extern void second(void *);
void proofEvaGeneratedEntry(void) {
 NetContext context,partial;NetInterface interfaces[1];char payload[1];
 int c=Frama_C_interval(0,2),p=Frama_C_interval(0,2),v=Frama_C_interval(0,2),rotation=Frama_C_interval(0,3);
 NetTimerCallback callback=c==0?NULL:c==1?first:second;
 void *param=p==0?NULL:p==1?payload:payload+1;void *other=p==0?payload:NULL;
 NetInterface *interface=v==0?NULL:v==1?interfaces:interfaces+1;NetInterface *different=v==0?interfaces:NULL;
 int mode0=(rotation+0)%3;
 context.timerCallbacks[0].callback=mode0==2?(c==1?second:first):callback;
 context.timerCallbacks[0].param=mode0==1?other:param;
 context.timerCallbacks[0].timerValue=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.timerCallbacks[0].timerPeriod=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 int mode1=(rotation+1)%3;
 context.timerCallbacks[1].callback=mode1==2?(c==1?second:first):callback;
 context.timerCallbacks[1].param=mode1==1?other:param;
 context.timerCallbacks[1].timerValue=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.timerCallbacks[1].timerPeriod=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 int mode2=(rotation+2)%3;
 context.timerCallbacks[2].callback=mode2==2?(c==1?second:first):callback;
 context.timerCallbacks[2].param=mode2==1?other:param;
 context.timerCallbacks[2].timerValue=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.timerCallbacks[2].timerPeriod=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 int mode3=(rotation+3)%3;
 context.timerCallbacks[3].callback=mode3==2?(c==1?second:first):callback;
 context.timerCallbacks[3].param=mode3==1?other:param;
 context.timerCallbacks[3].timerValue=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.timerCallbacks[3].timerPeriod=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 int mode4=(rotation+4)%3;
 context.timerCallbacks[4].callback=mode4==2?(c==1?second:first):callback;
 context.timerCallbacks[4].param=mode4==1?other:param;
 context.timerCallbacks[4].timerValue=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.timerCallbacks[4].timerPeriod=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 int mode5=(rotation+5)%3;
 context.timerCallbacks[5].callback=mode5==2?(c==1?second:first):callback;
 context.timerCallbacks[5].param=mode5==1?other:param;
 context.timerCallbacks[5].timerValue=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.timerCallbacks[5].timerPeriod=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 error_t result=netDetachTimerCallback(&context,callback,param);
 /*@ assert status: result==NO_ERROR; */
 /*@ assert cleared_0: mode0==0 ==> context.timerCallbacks[0].timerValue==0 && context.timerCallbacks[0].timerPeriod==0 && context.timerCallbacks[0].callback==\null && context.timerCallbacks[0].param==\null; */
 /*@ assert initialized_0: \initialized(&context.timerCallbacks[0].timerValue) && \initialized(&context.timerCallbacks[0].timerPeriod) && \initialized(&context.timerCallbacks[0].callback) && \initialized(&context.timerCallbacks[0].param); */
 /*@ assert cleared_1: mode1==0 ==> context.timerCallbacks[1].timerValue==0 && context.timerCallbacks[1].timerPeriod==0 && context.timerCallbacks[1].callback==\null && context.timerCallbacks[1].param==\null; */
 /*@ assert initialized_1: \initialized(&context.timerCallbacks[1].timerValue) && \initialized(&context.timerCallbacks[1].timerPeriod) && \initialized(&context.timerCallbacks[1].callback) && \initialized(&context.timerCallbacks[1].param); */
 /*@ assert cleared_2: mode2==0 ==> context.timerCallbacks[2].timerValue==0 && context.timerCallbacks[2].timerPeriod==0 && context.timerCallbacks[2].callback==\null && context.timerCallbacks[2].param==\null; */
 /*@ assert initialized_2: \initialized(&context.timerCallbacks[2].timerValue) && \initialized(&context.timerCallbacks[2].timerPeriod) && \initialized(&context.timerCallbacks[2].callback) && \initialized(&context.timerCallbacks[2].param); */
 /*@ assert cleared_3: mode3==0 ==> context.timerCallbacks[3].timerValue==0 && context.timerCallbacks[3].timerPeriod==0 && context.timerCallbacks[3].callback==\null && context.timerCallbacks[3].param==\null; */
 /*@ assert initialized_3: \initialized(&context.timerCallbacks[3].timerValue) && \initialized(&context.timerCallbacks[3].timerPeriod) && \initialized(&context.timerCallbacks[3].callback) && \initialized(&context.timerCallbacks[3].param); */
 /*@ assert cleared_4: mode4==0 ==> context.timerCallbacks[4].timerValue==0 && context.timerCallbacks[4].timerPeriod==0 && context.timerCallbacks[4].callback==\null && context.timerCallbacks[4].param==\null; */
 /*@ assert initialized_4: \initialized(&context.timerCallbacks[4].timerValue) && \initialized(&context.timerCallbacks[4].timerPeriod) && \initialized(&context.timerCallbacks[4].callback) && \initialized(&context.timerCallbacks[4].param); */
 /*@ assert cleared_5: mode5==0 ==> context.timerCallbacks[5].timerValue==0 && context.timerCallbacks[5].timerPeriod==0 && context.timerCallbacks[5].callback==\null && context.timerCallbacks[5].param==\null; */
 /*@ assert initialized_5: \initialized(&context.timerCallbacks[5].timerValue) && \initialized(&context.timerCallbacks[5].timerPeriod) && \initialized(&context.timerCallbacks[5].callback) && \initialized(&context.timerCallbacks[5].param); */
 partial.timerCallbacks[0].callback=second;
 partial.timerCallbacks[1].callback=second;
 partial.timerCallbacks[2].callback=second;
 partial.timerCallbacks[3].callback=first;
 partial.timerCallbacks[3].param=payload;
 partial.timerCallbacks[4].callback=first;
 partial.timerCallbacks[4].param=payload;
 partial.timerCallbacks[5].callback=first;
 partial.timerCallbacks[5].param=payload;
 result=netDetachTimerCallback(&partial,first,payload);
 /*@ assert partial_status: result==NO_ERROR; */
 /*@ assert skipped_param_0: !\initialized(&partial.timerCallbacks[0].param); */
 /*@ assert skipped_times_0: !\initialized(&partial.timerCallbacks[0].timerValue) && !\initialized(&partial.timerCallbacks[0].timerPeriod); */
 /*@ assert skipped_param_1: !\initialized(&partial.timerCallbacks[1].param); */
 /*@ assert skipped_times_1: !\initialized(&partial.timerCallbacks[1].timerValue) && !\initialized(&partial.timerCallbacks[1].timerPeriod); */
 /*@ assert skipped_param_2: !\initialized(&partial.timerCallbacks[2].param); */
 /*@ assert skipped_times_2: !\initialized(&partial.timerCallbacks[2].timerValue) && !\initialized(&partial.timerCallbacks[2].timerPeriod); */
 /*@ assert duplicate_clear_3: partial.timerCallbacks[3].timerValue==0 && partial.timerCallbacks[3].timerPeriod==0 && partial.timerCallbacks[3].callback==\null && partial.timerCallbacks[3].param==\null; */
 /*@ assert duplicate_init_3: \initialized(&partial.timerCallbacks[3].timerValue) && \initialized(&partial.timerCallbacks[3].timerPeriod) && \initialized(&partial.timerCallbacks[3].callback) && \initialized(&partial.timerCallbacks[3].param); */
 /*@ assert duplicate_clear_4: partial.timerCallbacks[4].timerValue==0 && partial.timerCallbacks[4].timerPeriod==0 && partial.timerCallbacks[4].callback==\null && partial.timerCallbacks[4].param==\null; */
 /*@ assert duplicate_init_4: \initialized(&partial.timerCallbacks[4].timerValue) && \initialized(&partial.timerCallbacks[4].timerPeriod) && \initialized(&partial.timerCallbacks[4].callback) && \initialized(&partial.timerCallbacks[4].param); */
 /*@ assert duplicate_clear_5: partial.timerCallbacks[5].timerValue==0 && partial.timerCallbacks[5].timerPeriod==0 && partial.timerCallbacks[5].callback==\null && partial.timerCallbacks[5].param==\null; */
 /*@ assert duplicate_init_5: \initialized(&partial.timerCallbacks[5].timerValue) && \initialized(&partial.timerCallbacks[5].timerPeriod) && \initialized(&partial.timerCallbacks[5].callback) && \initialized(&partial.timerCallbacks[5].param); */
 /*@ assert unrelated_unwritten: !\initialized(&context.numInterfaces) && !\initialized(&partial.numInterfaces); */
}
