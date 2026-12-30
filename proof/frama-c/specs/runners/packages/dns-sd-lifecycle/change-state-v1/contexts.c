#include "core/net.h"
#include "dns_sd/dns_sd_responder.h"
#include "dns_sd/dns_sd_responder_misc.h"
extern volatile systime_t systemTicks;

void quiet(void)
{
   DnsSdResponderContext context;
   DnsSdResponderService service;
   context.stateChangeEvent = NULL;
   service.context = &context;
   systemTicks = 19;
   dnsSdResponderChangeState(&service, MDNS_STATE_PROBING, 17);
   /*@ assert quiet_state: service.state == MDNS_STATE_PROBING; */
   /*@ assert quiet_delay: service.timeout == 17; */
   /*@ assert quiet_count: service.retransmitCount == 0; */
   /*@ assert quiet_timestamp_initialized: \initialized(&service.timestamp); */
}

/*@ requires \valid(&service->state) && \valid(&service->timeout);
    terminates \true;
    exits \false;
    assigns service->state, service->timeout;
    ensures service->state == MDNS_STATE_INIT;
    ensures service->timeout == 42;
*/
void callbackMutate(DnsSdResponderService *service, NetInterface *interface,
   MdnsState state)
{
   (void) interface;
   (void) state;
   service->state = MDNS_STATE_INIT;
   service->timeout = 42;
}

void mutating(void)
{
   NetContext netContext;
   DnsSdResponderContext context;
   DnsSdResponderService service;
   context.stateChangeEvent = callbackMutate;
   context.netContext = &netContext;
   context.interface = NULL;
   service.context = &context;
   systemTicks = 23;
   dnsSdResponderChangeState(&service, MDNS_STATE_PROBING, 17);
   /*@ assert callback_state: service.state == MDNS_STATE_INIT; */
   /*@ assert callback_delay: service.timeout == 42; */
   /*@ assert callback_count: service.retransmitCount == 0; */
}

void falseQuiet(void)
{
   DnsSdResponderContext context;
   DnsSdResponderService service;
   context.stateChangeEvent = NULL;
   service.context = &context;
   systemTicks = 29;
   dnsSdResponderChangeState(&service, MDNS_STATE_PROBING, 17);
   /*@ assert negative_post: \false; */
}

void falseCallbackState(void)
{
   NetContext netContext;
   DnsSdResponderContext context;
   DnsSdResponderService service;
   context.stateChangeEvent = callbackMutate;
   context.netContext = &netContext;
   context.interface = NULL;
   service.context = &context;
   systemTicks = 31;
   dnsSdResponderChangeState(&service, MDNS_STATE_PROBING, 17);
   /*@ assert negative_general_state: service.state == MDNS_STATE_PROBING; */
}

void missingEvent(void)
{
   DnsSdResponderContext context;
   DnsSdResponderService service;
   service.context = &context;
   systemTicks = 37;
   dnsSdResponderChangeState(&service, MDNS_STATE_PROBING, 17);
}

void nullContext(void)
{
   DnsSdResponderService service;
   service.context = NULL;
   systemTicks = 41;
   dnsSdResponderChangeState(&service, MDNS_STATE_PROBING, 17);
}

void tickTieBreak(void)
{
   NetContext netContext;
   DnsSdResponderContext context;
   DnsSdResponderService service;
   context.netContext = &netContext;
   context.stateChangeEvent = callbackMutate;
   context.interface = NULL;
   context.services = &service;
   context.numServices = 1;
   service.context = &context;
   service.instanceName[0] = 'x';
   service.serviceName[0] = 'y';
   service.state = MDNS_STATE_PROBING;
   service.conflict = FALSE;
   service.tieBreakLost = TRUE;
   service.retransmitCount = 1;
   systemTicks = 43;
   dnsSdResponderTick(&context);
   /*@ assert tick_callback_state: service.state == MDNS_STATE_INIT; */
   /*@ assert tick_callback_delay: service.timeout == 42; */
}
