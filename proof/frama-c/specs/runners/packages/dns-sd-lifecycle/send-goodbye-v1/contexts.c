#include "core/net.h"
#include "mdns/mdns_common.h"
#include "mdns/mdns_responder.h"
#include "dns_sd/dns_sd_responder.h"
#include "dns_sd/dns_sd_responder_misc.h"
static NetContext goodbye_net;
static NetInterface goodbye_interface;
static MdnsResponderContext goodbye_responder;
static DnsSdResponderContext goodbye_context;
static DnsSdResponderService goodbye_service;
static void setup(void)
{
  goodbye_net.interfaces = &goodbye_interface; goodbye_net.numInterfaces = 1;
  goodbye_interface.netContext = &goodbye_net; goodbye_interface.linkState = FALSE;
  goodbye_interface.mdnsResponderContext = &goodbye_responder;
  goodbye_context.interface = &goodbye_interface; goodbye_service.context = &goodbye_context;
  goodbye_service.instanceName[0]='x'; goodbye_service.instanceName[1]=0;
  goodbye_service.serviceName[0]='y'; goodbye_service.serviceName[1]=0;
  goodbye_responder.hostname[0]='n'; goodbye_responder.hostname[1]=0;
  goodbye_service.metadataLen=0;
}
void ordinary(void) { setup(); error_t e=dnsSdResponderSendGoodbye(&goodbye_service); /*@ assert status_set: e == NO_ERROR || e == ERROR_FAILURE || e == ERROR_OUT_OF_RESOURCES || e == ERROR_OUT_OF_MEMORY || e == ERROR_INVALID_NAME || e == ERROR_MESSAGE_TOO_LONG; */ }
void invalidService(void)
{
  DnsSdResponderService sparse;
  DnsSdResponderContext c;
  NetInterface i;
  sparse.context=&c; c.interface=&i; i.mdnsResponderContext=0;
  sparse.serviceName[0]='.'; sparse.serviceName[1]=0;
  error_t e=dnsSdResponderSendGoodbye(&sparse);
  /*@ assert rejected_or_allocation_failure: e == ERROR_INVALID_NAME || e == ERROR_FAILURE || e == ERROR_OUT_OF_RESOURCES; */
}
void nullInterface(void)
{
  DnsSdResponderService sparse; DnsSdResponderContext c;
  sparse.context=&c; c.interface=0;
  (void)dnsSdResponderSendGoodbye(&sparse);
}
void missingContext(void)
{
  DnsSdResponderService sparse;
  (void)dnsSdResponderSendGoodbye(&sparse);
}
void nullService(void) { (void)dnsSdResponderSendGoodbye(0); }
void falseReturn(void)
{
  setup(); error_t e=dnsSdResponderSendGoodbye(&goodbye_service);
  /*@ assert negative_post: e == -1; */
}

/* Reached-name initialized NULL interface remains an open success-path domain. */
void initializedNullInterface(void)
{
 setup(); goodbye_context.interface=0;
 (void)dnsSdResponderSendGoodbye(&goodbye_service);
}
