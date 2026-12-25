#include "coap/coap_server_observe.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 CoapServerContext context;CoapObserver observers[2];CoapResource resource;NetInterface interface;
 uint8_t token[8];for(unsigned j=0;j<8;j++)token[j]=(uint8_t)Frama_C_interval(0,255);
 context.numObservers=2;context.observers=observers;
 context.localInterface=&interface;osMemset(&context.localIpAddr,0,sizeof context.localIpAddr);osMemset(&context.remoteIpAddr,0,sizeof context.remoteIpAddr);context.remotePort=(uint16_t)Frama_C_interval(0,65535);
 observers[0].state=COAP_OBSERVER_STATE_REGISTERED;observers[1].state=COAP_OBSERVER_STATE_UNREGISTERED;
 systemTicks=Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 CoapObserver *result=coapServerCreateObserver(&context,token,8,&resource);
 /*@ assert found: result==&observers[1]; */
 /*@ assert registered: observers[1].state==COAP_OBSERVER_STATE_REGISTERED; */
 /*@ assert token_length: observers[1].tokenLen==8; */
 /*@ assert token_initialized: \initialized(observers[1].token+(0..7)); */
 /*@ assert token_value: \forall integer k;0<=k<8 ==> observers[1].token[k]==token[k]; */
 /*@ assert resource: observers[1].resource==&resource; */
 /*@ assert interface: observers[1].interface==&interface; */
 /*@ assert same_sample: observers[1].retransmitTimestamp==observers[1].ackTimestamp; */
 /*@ assert other_unwritten: !\initialized(&observers[0].tokenLen); */
 CoapServerContext full;full.numObservers=2;full.observers=observers;
 result=coapServerCreateObserver(&full,NULL,SIZE_MAX,NULL);
 /*@ assert full: result==\null; */
 CoapServerContext empty;empty.numObservers=0;
 result=coapServerCreateObserver(&empty,NULL,SIZE_MAX,NULL);
 /*@ assert empty: result==\null; */
 observers[0].state=COAP_OBSERVER_STATE_UNREGISTERED;context.numObservers=UINT32_MAX;
 uint8_t unwritten;result=coapServerCreateObserver(&context,&unwritten,0,NULL);
 /*@ assert max_count_first: result==&observers[0]; */
 /*@ assert zero_token_length: observers[0].tokenLen==0; */
 /*@ assert null_resource: observers[0].resource==\null; */
}
