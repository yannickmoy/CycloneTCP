#include "core/probe_net.h"
#include "mdns/mdns_common.h"
#include "mdns/mdns_responder.h"
#include "dns_sd/dns_sd_responder.h"
#include "dns_sd/dns_sd_responder_misc.h"
static NetContext probe_net;
static NetInterface probe_interface;
static MdnsResponderContext probe_responder;
static DnsSdResponderContext probe_context;
static DnsSdResponderService probe_service;
static void setup(void)
{
  probe_net.interfaces = &probe_interface; probe_net.numInterfaces = 1;
  probe_interface.netContext = &probe_net; probe_interface.linkState = FALSE;
  probe_interface.mdnsResponderContext = &probe_responder;
  probe_context.interface = &probe_interface; probe_service.context = &probe_context;
  probe_service.instanceName[0]='x'; probe_service.instanceName[1]=0;
  probe_service.serviceName[0]='y'; probe_service.serviceName[1]=0;
  probe_responder.hostname[0]='n'; probe_responder.hostname[1]=0;
  probe_service.metadataLen=0;
}
void ordinary(void) { setup(); error_t e=dnsSdResponderSendProbe(&probe_service); /*@ assert status_set: e == NO_ERROR || e == ERROR_FAILURE || e == ERROR_OUT_OF_RESOURCES || e == ERROR_OUT_OF_MEMORY || e == ERROR_INVALID_NAME || e == ERROR_MESSAGE_TOO_LONG; */ }
void invalidInstance(void)
{
  DnsSdResponderService sparse;
  DnsSdResponderContext c;
  NetInterface i;
  sparse.context=&c; c.interface=&i; i.mdnsResponderContext=0;
  sparse.instanceName[0]='.'; sparse.instanceName[1]=0;
  error_t e=dnsSdResponderSendProbe(&sparse);
  /*@ assert rejected_or_allocation_failure: e == ERROR_INVALID_NAME || e == ERROR_FAILURE || e == ERROR_OUT_OF_RESOURCES; */
}
void nullInterface(void)
{
  DnsSdResponderService sparse; DnsSdResponderContext c;
  sparse.context=&c; c.interface=0;
  (void)dnsSdResponderSendProbe(&sparse);
}
void missingContext(void)
{
  DnsSdResponderService sparse;
  (void)dnsSdResponderSendProbe(&sparse);
}
void nullService(void) { (void)dnsSdResponderSendProbe(0); }
void falseReturn(void)
{
  setup(); error_t e=dnsSdResponderSendProbe(&probe_service);
  /*@ assert negative_post: e == -1; */
}
