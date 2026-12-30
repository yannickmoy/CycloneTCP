#include "core/net.h"
#include "mdns/mdns_common.h"
#include "mdns/mdns_responder.h"
#include "dns_sd/dns_sd_responder.h"
#include "dns_sd/dns_sd_responder_misc.h"
static NetContext announcement_net;
static NetInterface announcement_interface;
static MdnsResponderContext announcement_responder;
static DnsSdResponderContext announcement_context;
static DnsSdResponderService announcement_service;
static void setup(void)
{
  announcement_net.interfaces = &announcement_interface; announcement_net.numInterfaces = 1;
  announcement_interface.netContext = &announcement_net; announcement_interface.linkState = FALSE;
  announcement_interface.mdnsResponderContext = &announcement_responder;
  announcement_context.interface = &announcement_interface; announcement_service.context = &announcement_context;
  announcement_service.instanceName[0]='x'; announcement_service.instanceName[1]=0;
  announcement_service.serviceName[0]='y'; announcement_service.serviceName[1]=0;
  announcement_responder.hostname[0]='n'; announcement_responder.hostname[1]=0;
  announcement_service.metadataLen=0;
}
void ordinary(void) { setup(); error_t e=dnsSdResponderSendAnnouncement(&announcement_service); /*@ assert status_set: e == NO_ERROR || e == ERROR_FAILURE || e == ERROR_OUT_OF_RESOURCES || e == ERROR_OUT_OF_MEMORY || e == ERROR_INVALID_NAME || e == ERROR_MESSAGE_TOO_LONG; */ }
void invalidService(void)
{
  DnsSdResponderService sparse;
  DnsSdResponderContext c;
  NetInterface i;
  sparse.context=&c; c.interface=&i; i.mdnsResponderContext=0;
  sparse.serviceName[0]='.'; sparse.serviceName[1]=0;
  error_t e=dnsSdResponderSendAnnouncement(&sparse);
  /*@ assert rejected_or_allocation_failure: e == ERROR_INVALID_NAME || e == ERROR_FAILURE || e == ERROR_OUT_OF_RESOURCES; */
}
void nullInterface(void)
{
  DnsSdResponderService sparse; DnsSdResponderContext c;
  sparse.context=&c; c.interface=0;
  (void)dnsSdResponderSendAnnouncement(&sparse);
}
void missingContext(void)
{
  DnsSdResponderService sparse;
  (void)dnsSdResponderSendAnnouncement(&sparse);
}
void nullService(void) { (void)dnsSdResponderSendAnnouncement(0); }
void falseReturn(void)
{
  setup(); error_t e=dnsSdResponderSendAnnouncement(&announcement_service);
  /*@ assert negative_post: e == -1; */
}

/* Reached-name initialized NULL interface remains an open success-path domain. */
void initializedNullInterface(void)
{
 setup(); announcement_context.interface=0;
 (void)dnsSdResponderSendAnnouncement(&announcement_service);
}
