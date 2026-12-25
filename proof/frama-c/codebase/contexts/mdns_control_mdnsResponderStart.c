#include "mdns/mdns_responder.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(MdnsState)==4 && (MdnsState)-1>0 && sizeof(bool_t)==4 && (bool_t)-1<0,"Reviewed mDNS scalar layout");
_Static_assert(TRACE_LEVEL_INFO==4,"Reviewed INFO trace threshold");
#if (MDNS_TRACE_LEVEL >= 4)
#error These controls require the recorded profile without INFO output
#endif
void proofEvaGeneratedEntry(void) {
 MdnsResponderContext context;NetContext net;context.netContext=&net;
 uint32_t marker=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.ttl=marker;
 error_t error=mdnsResponderStart(NULL);
 /*@ assert null_rejected: error==ERROR_INVALID_PARAMETER; */
 /*@ assert state_unwritten: !\initialized(&context.state); */
 /*@ assert running_unwritten: !\initialized(&context.running); */
 error=mdnsResponderStart(&context);
 /*@ assert state_reset: error==NO_ERROR && context.state==MDNS_STATE_INIT; */
 /*@ assert running_set: context.running==TRUE; */
 /*@ assert fields_initialized: \initialized(&context.state) && \initialized(&context.running); */
 context.state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);context.running=Frama_C_interval(INT_MIN,INT_MAX);
 error=mdnsResponderStart(&context);
 /*@ assert repeated_reset: error==NO_ERROR && context.state==MDNS_STATE_INIT && context.running==TRUE; */
 /*@ assert ttl_preserved: context.ttl==marker; */
 /*@ assert parent_preserved: context.netContext==&net; */
 /*@ assert callback_unwritten: !\initialized(&context.stateChangeEvent); */
 /*@ assert interface_unwritten: !\initialized(&context.interface); */
 /*@ assert hostname_unwritten: !\initialized(&context.hostname[0]); */
 /*@ assert mutex_unwritten: !\initialized(&net.mutex); */
}
