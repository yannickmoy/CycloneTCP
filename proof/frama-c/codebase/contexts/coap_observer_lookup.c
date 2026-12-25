#include "coap/coap_server_observe.c"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 CoapServerContext context;CoapObserver observers[2];uint8_t token=(uint8_t)Frama_C_interval(0,255);
 context.numObservers=2;context.observers=observers;context.localInterface=NULL;
 context.localIpAddr.length=0;context.remoteIpAddr.length=0;context.remotePort=(uint16_t)Frama_C_interval(0,65535);
 observers[0].state=COAP_OBSERVER_STATE_UNREGISTERED;
 observers[1].state=COAP_OBSERVER_STATE_REGISTERED;observers[1].interface=NULL;
 observers[1].serverIpAddr.length=0;observers[1].clientIpAddr.length=0;observers[1].clientPort=context.remotePort;
 observers[1].tokenLen=1;observers[1].token[0]=token;
 CoapObserver *result=coapServerFindObserver(&context,&token,1);
 /*@ assert found: result==&observers[1]; */
 /*@ assert state_frame: observers[1].state==COAP_OBSERVER_STATE_REGISTERED; */
 /*@ assert other_unwritten: !\initialized(&observers[0].tokenLen); */
 result=coapServerFindObserver(&context,NULL,SIZE_MAX);
 /*@ assert length_mismatch: result==\null; */
 observers[1].state=COAP_OBSERVER_STATE_UNREGISTERED;
 CoapServerContext inactive;inactive.numObservers=2;inactive.observers=observers;
 result=coapServerFindObserver(&inactive,NULL,SIZE_MAX);
 /*@ assert inactive: result==\null; */
 /*@ assert interface_unwritten: !\initialized(&inactive.localInterface); */
 CoapServerContext empty;empty.numObservers=0;
 result=coapServerFindObserver(&empty,NULL,SIZE_MAX);
 /*@ assert empty: result==\null; */
 observers[0].state=(CoapObserverState)UINT32_MAX;observers[0].interface=NULL;
 observers[0].serverIpAddr.length=0;observers[0].clientIpAddr.length=0;observers[0].clientPort=context.remotePort;observers[0].tokenLen=0;context.numObservers=UINT32_MAX;
 uint8_t unwritten;result=coapServerFindObserver(&context,&unwritten,0);
 /*@ assert max_count_first: result==&observers[0]; */
}
