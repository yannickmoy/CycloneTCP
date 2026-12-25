#include "core/net_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
_Static_assert(NET_MAX_LINK_CHANGE_CALLBACKS==6,"Reviewed six-slot callback table");
extern void first(NetInterface *,bool_t,void *);
extern void second(NetInterface *,bool_t,void *);
void proofEvaGeneratedEntry(void) {
 NetContext context,partial;NetInterface interfaces[1];char payload[1];
 int c=Frama_C_interval(0,2),p=Frama_C_interval(0,2),v=Frama_C_interval(0,2),rotation=Frama_C_interval(0,3);
 NetLinkChangeCallback callback=c==0?NULL:c==1?first:second;
 void *param=p==0?NULL:p==1?payload:payload+1;void *other=p==0?payload:NULL;
 NetInterface *interface=v==0?NULL:v==1?interfaces:interfaces+1;NetInterface *different=v==0?interfaces:NULL;
 int mode0=(rotation+0)%4;
 context.linkChangeCallbacks[0].interface=mode0==3?different:interface;
 context.linkChangeCallbacks[0].callback=mode0==2?(c==1?second:first):callback;
 context.linkChangeCallbacks[0].param=mode0==1?other:param;
 int mode1=(rotation+1)%4;
 context.linkChangeCallbacks[1].interface=mode1==3?different:interface;
 context.linkChangeCallbacks[1].callback=mode1==2?(c==1?second:first):callback;
 context.linkChangeCallbacks[1].param=mode1==1?other:param;
 int mode2=(rotation+2)%4;
 context.linkChangeCallbacks[2].interface=mode2==3?different:interface;
 context.linkChangeCallbacks[2].callback=mode2==2?(c==1?second:first):callback;
 context.linkChangeCallbacks[2].param=mode2==1?other:param;
 int mode3=(rotation+3)%4;
 context.linkChangeCallbacks[3].interface=mode3==3?different:interface;
 context.linkChangeCallbacks[3].callback=mode3==2?(c==1?second:first):callback;
 context.linkChangeCallbacks[3].param=mode3==1?other:param;
 int mode4=(rotation+4)%4;
 context.linkChangeCallbacks[4].interface=mode4==3?different:interface;
 context.linkChangeCallbacks[4].callback=mode4==2?(c==1?second:first):callback;
 context.linkChangeCallbacks[4].param=mode4==1?other:param;
 int mode5=(rotation+5)%4;
 context.linkChangeCallbacks[5].interface=mode5==3?different:interface;
 context.linkChangeCallbacks[5].callback=mode5==2?(c==1?second:first):callback;
 context.linkChangeCallbacks[5].param=mode5==1?other:param;
 error_t result=netDetachLinkChangeCallback(&context,interface,callback,param);
 /*@ assert status: result==NO_ERROR; */
 /*@ assert cleared_0: mode0==0 ==> context.linkChangeCallbacks[0].interface==\null && context.linkChangeCallbacks[0].callback==\null && context.linkChangeCallbacks[0].param==\null; */
 /*@ assert initialized_0: \initialized(&context.linkChangeCallbacks[0].interface) && \initialized(&context.linkChangeCallbacks[0].callback) && \initialized(&context.linkChangeCallbacks[0].param); */
 /*@ assert cleared_1: mode1==0 ==> context.linkChangeCallbacks[1].interface==\null && context.linkChangeCallbacks[1].callback==\null && context.linkChangeCallbacks[1].param==\null; */
 /*@ assert initialized_1: \initialized(&context.linkChangeCallbacks[1].interface) && \initialized(&context.linkChangeCallbacks[1].callback) && \initialized(&context.linkChangeCallbacks[1].param); */
 /*@ assert cleared_2: mode2==0 ==> context.linkChangeCallbacks[2].interface==\null && context.linkChangeCallbacks[2].callback==\null && context.linkChangeCallbacks[2].param==\null; */
 /*@ assert initialized_2: \initialized(&context.linkChangeCallbacks[2].interface) && \initialized(&context.linkChangeCallbacks[2].callback) && \initialized(&context.linkChangeCallbacks[2].param); */
 /*@ assert cleared_3: mode3==0 ==> context.linkChangeCallbacks[3].interface==\null && context.linkChangeCallbacks[3].callback==\null && context.linkChangeCallbacks[3].param==\null; */
 /*@ assert initialized_3: \initialized(&context.linkChangeCallbacks[3].interface) && \initialized(&context.linkChangeCallbacks[3].callback) && \initialized(&context.linkChangeCallbacks[3].param); */
 /*@ assert cleared_4: mode4==0 ==> context.linkChangeCallbacks[4].interface==\null && context.linkChangeCallbacks[4].callback==\null && context.linkChangeCallbacks[4].param==\null; */
 /*@ assert initialized_4: \initialized(&context.linkChangeCallbacks[4].interface) && \initialized(&context.linkChangeCallbacks[4].callback) && \initialized(&context.linkChangeCallbacks[4].param); */
 /*@ assert cleared_5: mode5==0 ==> context.linkChangeCallbacks[5].interface==\null && context.linkChangeCallbacks[5].callback==\null && context.linkChangeCallbacks[5].param==\null; */
 /*@ assert initialized_5: \initialized(&context.linkChangeCallbacks[5].interface) && \initialized(&context.linkChangeCallbacks[5].callback) && \initialized(&context.linkChangeCallbacks[5].param); */
 partial.linkChangeCallbacks[0].interface=NULL;
 partial.linkChangeCallbacks[1].interface=NULL;
 partial.linkChangeCallbacks[2].interface=interfaces;
 partial.linkChangeCallbacks[2].callback=second;
 partial.linkChangeCallbacks[3].interface=interfaces;
 partial.linkChangeCallbacks[3].callback=second;
 partial.linkChangeCallbacks[4].interface=interfaces;
 partial.linkChangeCallbacks[4].callback=first;
 partial.linkChangeCallbacks[4].param=payload;
 partial.linkChangeCallbacks[5].interface=interfaces;
 partial.linkChangeCallbacks[5].callback=first;
 partial.linkChangeCallbacks[5].param=payload;
 result=netDetachLinkChangeCallback(&partial,interfaces,first,payload);
 /*@ assert partial_status: result==NO_ERROR; */
 /*@ assert skipped_param_0: !\initialized(&partial.linkChangeCallbacks[0].param); */
 /*@ assert skipped_callback_0: !\initialized(&partial.linkChangeCallbacks[0].callback); */
 /*@ assert skipped_param_1: !\initialized(&partial.linkChangeCallbacks[1].param); */
 /*@ assert skipped_callback_1: !\initialized(&partial.linkChangeCallbacks[1].callback); */
 /*@ assert skipped_param_2: !\initialized(&partial.linkChangeCallbacks[2].param); */
 /*@ assert skipped_param_3: !\initialized(&partial.linkChangeCallbacks[3].param); */
 /*@ assert duplicate_clear_4: partial.linkChangeCallbacks[4].interface==\null && partial.linkChangeCallbacks[4].callback==\null && partial.linkChangeCallbacks[4].param==\null; */
 /*@ assert duplicate_init_4: \initialized(&partial.linkChangeCallbacks[4].interface) && \initialized(&partial.linkChangeCallbacks[4].callback) && \initialized(&partial.linkChangeCallbacks[4].param); */
 /*@ assert duplicate_clear_5: partial.linkChangeCallbacks[5].interface==\null && partial.linkChangeCallbacks[5].callback==\null && partial.linkChangeCallbacks[5].param==\null; */
 /*@ assert duplicate_init_5: \initialized(&partial.linkChangeCallbacks[5].interface) && \initialized(&partial.linkChangeCallbacks[5].callback) && \initialized(&partial.linkChangeCallbacks[5].param); */
 /*@ assert unrelated_unwritten: !\initialized(&context.numInterfaces) && !\initialized(&partial.numInterfaces); */
}
