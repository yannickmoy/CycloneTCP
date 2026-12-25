#include "mdns/mdns_responder.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(MdnsState)==4 && (MdnsState)-1>0 && sizeof(bool_t)==4 && (bool_t)-1<0,"Reviewed mDNS scalar layout");
void proofEvaGeneratedEntry(void) {
 MdnsResponderContext context;NetContext net;context.netContext=&net;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.ttl=marker;
 MdnsState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.state=state;
 MdnsState result=mdnsResponderGetState(&context);
 /*@ assert exact_state: result==state; */
 /*@ assert state_preserved: context.state==state; */
 context.state=MDNS_STATE_INIT;result=mdnsResponderGetState(&context);
 /*@ assert state_MDNS_STATE_INIT: result==MDNS_STATE_INIT; */
 context.state=MDNS_STATE_IDLE;result=mdnsResponderGetState(&context);
 /*@ assert state_MDNS_STATE_IDLE: result==MDNS_STATE_IDLE; */
 context.state=UINT32_MAX;result=mdnsResponderGetState(&context);
 /*@ assert state_UINT32_MAX: result==UINT32_MAX; */
 /*@ assert running_unwritten: !\initialized(&context.running); */
 /*@ assert ttl_preserved: context.ttl==marker; */
 /*@ assert parent_preserved: context.netContext==&net; */
 /*@ assert callback_unwritten: !\initialized(&context.stateChangeEvent); */
 /*@ assert interface_unwritten: !\initialized(&context.interface); */
 /*@ assert hostname_unwritten: !\initialized(&context.hostname[0]); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
}
