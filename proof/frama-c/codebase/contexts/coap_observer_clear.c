#include "coap/coap_server_observe.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
_Static_assert(sizeof(CoapObserverState)==4 && (CoapObserverState)-1>0,"Reviewed full uint32 enum representation");
#if COAP_TRACE_LEVEL >= 4
#error Default caller is scoped below INFO tracing
#endif
void proofEvaGeneratedEntry(void) {
 CoapObserver observer;
 observer.state=COAP_OBSERVER_STATE_UNREGISTERED;
 coapServerDeleteObserver(&observer);
 /*@ assert inactive_state: observer.state==0; */
 /*@ assert inactive_resource_unwritten: !\initialized(&observer.resource); */
 /*@ assert inactive_token_unwritten: !\initialized(&observer.token[0]); */
 /*@ assert inactive_changed_unwritten: !\initialized(&observer.changed); */
 observer.state=(CoapObserverState)Frama_C_unsigned_long_long_interval(1,UINT32_MAX);
 coapServerDeleteObserver(&observer);
 /*@ assert active_initialized: \initialized((char *)&observer+(0..sizeof(observer)-1)); */
 /*@ assert active_zero: \forall integer k;0<=k<sizeof(observer) ==> ((char *)&observer)[k]==0; */
 char pattern=(char)Frama_C_interval(CHAR_MIN,CHAR_MAX);
 osMemset(&observer,pattern,sizeof observer);
 observer.state=(CoapObserverState)Frama_C_unsigned_long_long_interval(1,UINT32_MAX);
 coapServerDeleteObserver(&observer);
 /*@ assert patterned_initialized: \initialized((char *)&observer+(0..sizeof(observer)-1)); */
 /*@ assert patterned_zero: \forall integer k;0<=k<sizeof(observer) ==> ((char *)&observer)[k]==0; */
 coapServerDeleteObserver(&observer);
 /*@ assert repeated_zero: \forall integer k;0<=k<sizeof(observer) ==> ((char *)&observer)[k]==0; */
 static const CoapObserver readonly={0};coapServerDeleteObserver((CoapObserver *)&readonly);
 /*@ assert readonly_unchanged: readonly.state==0; */
}
