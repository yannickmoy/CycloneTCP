#include "core/net.h"
#include "dns_sd/dns_sd_responder.h"
/* Deliberately sparse contexts: no whole-interface or unused-service initialization. */
void nullInit(void) { error_t e=dnsSdResponderInit(NULL,NULL); /*@ assert early_error: e == ERROR_INVALID_PARAMETER; */ }
void nullContext(void) { DnsSdResponderSettings s; error_t e=dnsSdResponderInit(NULL,&s); /*@ assert early_error: e == ERROR_INVALID_PARAMETER; */ }
static const DnsSdResponderContext readonly_context;
void nullSettings(void) { error_t e=dnsSdResponderInit((DnsSdResponderContext*)&readonly_context,NULL); /*@ assert early_error: e == ERROR_INVALID_PARAMETER; */ }
void nullInterface(void) { DnsSdResponderSettings s; s.interface=NULL; error_t e=dnsSdResponderInit((DnsSdResponderContext*)&readonly_context,&s); /*@ assert early_error: e == ERROR_INVALID_PARAMETER; */ }
void nullServices(void) { NetInterface i; DnsSdResponderSettings s; s.interface=&i;s.services=NULL; error_t e=dnsSdResponderInit((DnsSdResponderContext*)&readonly_context,&s); /*@ assert early_error: e == ERROR_INVALID_PARAMETER; */ }
void zeroCount(void) { NetInterface i; DnsSdResponderService v; DnsSdResponderSettings s; s.interface=&i;s.services=&v;s.numServices=0; error_t e=dnsSdResponderInit((DnsSdResponderContext*)&readonly_context,&s); /*@ assert early_error: e == ERROR_INVALID_PARAMETER; */ }
void initOne(void) { NetContext n; NetInterface i; DnsSdResponderContext c; DnsSdResponderService v; DnsSdResponderSettings s; i.netContext=&n;s.interface=&i;s.services=&v;s.numServices=1;s.numAnnouncements=0;s.ttl=0;s.stateChangeEvent=NULL; error_t e=dnsSdResponderInit(&c,&s); /*@ assert initialized_result: e==NO_ERROR; */ /*@ assert attached_result: i.dnsSdResponderContext==&c; */ /*@ assert service_result: v.context==&c && v.state==MDNS_STATE_INIT; */ }
void initTwo(void) { NetContext n; NetInterface i; DnsSdResponderContext c; DnsSdResponderService v[2]; DnsSdResponderSettings s; i.netContext=&n;s.interface=&i;s.services=v;s.numServices=2;s.numAnnouncements=3;s.ttl=4500;s.stateChangeEvent=NULL; error_t e=dnsSdResponderInit(&c,&s); /*@ assert initialized_result: e==NO_ERROR; */ /*@ assert second_result: v[1].context==&c && v[1].state==MDNS_STATE_INIT; */ }
void missingInterface(void) { DnsSdResponderContext c; DnsSdResponderSettings s; dnsSdResponderInit(&c,&s); }
void missingServices(void) { NetInterface i; DnsSdResponderContext c; DnsSdResponderSettings s; s.interface=&i;dnsSdResponderInit(&c,&s); }
void missingCount(void) { NetInterface i; DnsSdResponderContext c; DnsSdResponderService v; DnsSdResponderSettings s; s.interface=&i;s.services=&v;dnsSdResponderInit(&c,&s); }
void missingNetwork(void) { NetInterface i; DnsSdResponderContext c; DnsSdResponderService v; DnsSdResponderSettings s; s.interface=&i;s.services=&v;s.numServices=1;s.numAnnouncements=0;s.ttl=0;s.stateChangeEvent=NULL;dnsSdResponderInit(&c,&s); }
void nullNetwork(void) { NetInterface i; DnsSdResponderContext c; DnsSdResponderService v; DnsSdResponderSettings s; i.netContext=NULL;s.interface=&i;s.services=&v;s.numServices=1;s.numAnnouncements=0;s.ttl=0;s.stateChangeEvent=NULL;dnsSdResponderInit(&c,&s); }
void contextSettingsAlias(void) { NetContext n; NetInterface i; union { DnsSdResponderContext c; DnsSdResponderSettings s; } u; DnsSdResponderService v; i.netContext=&n;u.s.interface=&i;u.s.services=&v;u.s.numServices=1;u.s.numAnnouncements=0;u.s.ttl=0;u.s.stateChangeEvent=NULL;dnsSdResponderInit(&u.c,&u.s); }
void settingsServicesAlias(void) { NetContext n; NetInterface i; DnsSdResponderContext c; union { DnsSdResponderSettings s; DnsSdResponderService v[2]; } u; i.netContext=&n;u.s.interface=&i;u.s.services=u.v;u.s.numServices=2;u.s.numAnnouncements=0;u.s.ttl=4500;u.s.stateChangeEvent=NULL;error_t e=dnsSdResponderInit(&c,&u.s); /*@ assert alias_result: e==NO_ERROR; */ }
void nullDeinit(void) { dnsSdResponderDeinit(NULL); /*@ assert returned: \true; */ }
void sparseDeinit(void) { NetContext n; NetInterface i; DnsSdResponderContext c; c.netContext=&n;c.interface=&i;dnsSdResponderDeinit(&c); /*@ assert detached_result: i.dnsSdResponderContext==\null; */ /*@ assert byte_result: ((unsigned char*)&c)[0]==0; */ }
void missingDeinitNetwork(void) { NetInterface i; DnsSdResponderContext c;c.interface=&i;dnsSdResponderDeinit(&c); }
void nullDeinitInterface(void) { NetContext n; DnsSdResponderContext c;c.netContext=&n;c.interface=NULL;dnsSdResponderDeinit(&c); }
/* Constructed lifecycle, not an ordinary project caller. */
void lifecycle(void) { NetContext n;NetInterface i;DnsSdResponderContext c;DnsSdResponderService v;DnsSdResponderSettings s;i.netContext=&n;s.interface=&i;s.services=&v;s.numServices=1;s.numAnnouncements=2;s.ttl=4500;s.stateChangeEvent=NULL;error_t e=dnsSdResponderInit(&c,&s);if(e==NO_ERROR){dnsSdResponderDeinit(&c);/*@ assert detached_result: i.dnsSdResponderContext==\null; */ /*@ assert service_untouched: v.context==&c; */} }
void mutexNull(void) { osAcquireMutex(NULL);osReleaseMutex(NULL); }
void falseInit(void) { error_t e=dnsSdResponderInit(NULL,NULL); /*@ assert negative_post: e==NO_ERROR; */ }
void falseDeinit(void) { dnsSdResponderDeinit(NULL); /*@ assert negative_post: \false; */ }
void falseMutex(void) { unsigned x=3;osAcquireMutex(NULL);osReleaseMutex(NULL);/*@ assert negative_post: x==4; */ }
