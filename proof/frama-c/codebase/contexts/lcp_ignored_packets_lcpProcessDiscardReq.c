#include "ppp/lcp.c"
#include <__fc_builtin.h>
#include <stdint.h>
#if PPP_TRACE_LEVEL >= 4
#error Requires ordinary below-INFO tracing
#endif
_Static_assert(PPP_SUPPORT==ENABLED && sizeof(uint_t)==4 && TRACE_LEVEL_INFO==4,"Reviewed PPP profile and INFO threshold");
void proofEvaGeneratedEntry(void) {
 PppContext context;PppDiscardReqPacket packet;
 error_t result=lcpProcessDiscardReq(NULL,NULL);
 /*@ assert null_status: result==NO_ERROR; */
 result=lcpProcessDiscardReq(&context,&packet);
 /*@ assert unwritten_status: result==NO_ERROR; */
 /*@ assert state_unwritten: !\initialized(&context.pppPhase); */
 /*@ assert packet_unwritten: !\initialized(&packet.identifier); */
 result=lcpProcessDiscardReq(&context+1,&packet+1);
 /*@ assert one_past_status: result==NO_ERROR; */
 uint_t marker=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint8_t identifier=(uint8_t)Frama_C_interval(0,UINT8_MAX);
 context.timeout=marker;context.lcpFsm.restartCounter=marker;packet.identifier=identifier;
 result=lcpProcessDiscardReq(&context,&packet);
 /*@ assert live_status: result==NO_ERROR; */
 /*@ assert timeout_preserved: context.timeout==marker; */
 /*@ assert counter_preserved: context.lcpFsm.restartCounter==marker; */
 /*@ assert packet_preserved: packet.identifier==identifier; */
 /*@ assert pointer_still_unwritten: !\initialized(&context.interface); */
 const PppContext readonly;const PppDiscardReqPacket readonlyPacket;
 result=lcpProcessDiscardReq((PppContext *)&readonly,&readonlyPacket);
 /*@ assert readonly_status: result==NO_ERROR; */
 /*@ assert readonly_preserved: !\initialized(&readonly.timeout) && !\initialized(&readonlyPacket.identifier); */
 result=lcpProcessDiscardReq(NULL,&packet); /*@ assert null_context: result==NO_ERROR; */
 result=lcpProcessDiscardReq(&context,NULL); /*@ assert null_packet: result==NO_ERROR; */
}
