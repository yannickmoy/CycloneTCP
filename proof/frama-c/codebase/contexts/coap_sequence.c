#include "coap/coap_client_observe.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(CoapRequestState)==4 && (CoapRequestState)-1>0 && sizeof(systime_t)==4 && (systime_t)-1>0 && INT32_MIN == -2147483647-1,"Reviewed unsigned time/state and signed comparison profile");
void proofEvaGeneratedEntry(void) {
 CoapClientRequest request;
 CoapRequestState state=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint32_t v2=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systime_t t2=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 request.state=state;
 if(state!=COAP_REQ_STATE_OBSERVE) {
  bool_t result=coapClientCheckSequenceNumber(&request,v2,t2);
  /*@ assert initial_accepted: result == TRUE; */
  /*@ assert sequence_unwritten: !\initialized(&request.observeSeqNum); */
  /*@ assert timestamp_unwritten: !\initialized(&request.retransmitStartTime); */
 }
 request.state=COAP_REQ_STATE_OBSERVE;
 uint32_t v1=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 systime_t t1=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 request.observeSeqNum=v1;request.retransmitStartTime=t1;
 bool_t result=coapClientCheckSequenceNumber(&request,v2,t2);
 /*@ assert result_boolean: result == FALSE || result == TRUE; */
 /*@ assert exact_observation: result == ((v1 < v2 && v2-v1 < 0x00800000) || (v1 > v2 && v1-v2 > 0x00800000) || (int32_t)(uint32_t)(t2-(uint32_t)(t1+128000))>0); */
 /*@ assert sequence_preserved: request.observeSeqNum == v1; */
 /*@ assert timestamp_preserved: request.retransmitStartTime == t1; */
 /*@ assert state_preserved: request.state == COAP_REQ_STATE_OBSERVE; */
 /*@ assert context_pointer_unwritten: !\initialized(&request.context); */
 /*@ assert callback_unwritten: !\initialized(&request.callback); */
 request.observeSeqNum=7;request.retransmitStartTime=0;
 result=coapClientCheckSequenceNumber(&request,7,128000);
 /*@ assert timeout_boundary_rejected: result == FALSE; */
 result=coapClientCheckSequenceNumber(&request,7,128001);
 /*@ assert timeout_after_boundary_accepted: result == TRUE; */
 request.observeSeqNum=0;
 result=coapClientCheckSequenceNumber(&request,0x800000,0);
 /*@ assert half_range_forward_rejected: result == FALSE; */
 request.observeSeqNum=0x800000;
 result=coapClientCheckSequenceNumber(&request,0,0);
 /*@ assert half_range_reverse_rejected: result == FALSE; */
 request.observeSeqNum=0xFFFFFF;
 result=coapClientCheckSequenceNumber(&request,0,0);
 /*@ assert serial_wrap_accepted: result == TRUE; */
 request.observeSeqNum=7;request.retransmitStartTime=UINT32_MAX-127999;
 result=coapClientCheckSequenceNumber(&request,7,0);
 /*@ assert timer_wrap_boundary_rejected: result == FALSE; */
 result=coapClientCheckSequenceNumber(&request,7,1);
 /*@ assert timer_wrap_after_boundary_accepted: result == TRUE; */
 request.retransmitStartTime=0;
 result=coapClientCheckSequenceNumber(&request,7,128000U+0x80000000U);
 /*@ assert timer_half_range_rejected: result == FALSE; */
 request.observeSeqNum=UINT32_MAX;
 result=coapClientCheckSequenceNumber(&request,0,0);
 /*@ assert full_uint32_input_accepted: result == TRUE; */
}
