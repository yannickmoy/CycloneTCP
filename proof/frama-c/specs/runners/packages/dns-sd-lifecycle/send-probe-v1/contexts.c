#include "core/net.h"
#include "mdns/mdns_common.h"
#include "mdns/mdns_responder.h"
#include "dns_sd/dns_sd_responder.h"
#include "dns_sd/dns_sd_responder_misc.h"
static NetContext net;
static NetInterface interface;
static MdnsResponderContext responder;
static DnsSdResponderContext context;
static DnsSdResponderService service;
static void setup(void)
{
  net.interfaces = &interface; net.numInterfaces = 1;
  interface.netContext = &net; interface.linkState = FALSE;
  interface.mdnsResponderContext = &responder;
  context.interface = &interface; service.context = &context;
  service.instanceName[0]='x'; service.instanceName[1]=0;
  service.serviceName[0]='y'; service.serviceName[1]=0;
  responder.hostname[0]='n'; responder.hostname[1]=0;
  service.metadataLen=0;
}
void ordinary(void) { setup(); error_t e=dnsSdResponderSendProbe(&service); /*@ assert status_set: e == NO_ERROR || e == ERROR_FAILURE || e == ERROR_OUT_OF_RESOURCES || e == ERROR_OUT_OF_MEMORY || e == ERROR_INVALID_NAME || e == ERROR_MESSAGE_TOO_LONG; */ }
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
  setup(); error_t e=dnsSdResponderSendProbe(&service);
  /*@ assert negative_post: e == -1; */
}
