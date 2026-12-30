#include "core/net.h"
#include "dns_sd/dns_sd_responder.h"
#define SETUP(N) NetContext n; DnsSdResponderContext c; DnsSdResponderService s[N]; c.netContext=&n; c.numServices=N; c.services=s
void nullStart(void) { error_t e=dnsSdResponderStart(NULL); /*@ assert e == ERROR_INVALID_PARAMETER; */ }
void nullStop(void) { error_t e=dnsSdResponderStop(NULL); /*@ assert e == ERROR_INVALID_PARAMETER; */ }
void emptyStart(void) { NetContext n; DnsSdResponderContext c; c.netContext=&n; c.numServices=0; error_t e=dnsSdResponderStart(&c); /*@ assert e == NO_ERROR && c.running == 1; */ }
void emptyStop(void) { NetContext n; DnsSdResponderContext c; c.netContext=&n; c.numServices=0; error_t e=dnsSdResponderStop(&c); /*@ assert e == NO_ERROR && c.running == 0; */ }
void oneStart(void) { SETUP(1); error_t e=dnsSdResponderStart(&c); /*@ assert e == NO_ERROR && c.running == 1 && s[0].state == MDNS_STATE_INIT; */ }
void oneStop(void) { SETUP(1); error_t e=dnsSdResponderStop(&c); /*@ assert e == NO_ERROR && c.running == 0 && s[0].state == MDNS_STATE_INIT; */ }
void twoStart(void) { SETUP(2); error_t e=dnsSdResponderStart(&c); /*@ assert e == NO_ERROR && c.running == 1 && s[0].state == MDNS_STATE_INIT && s[1].state == MDNS_STATE_INIT; */ }
void twoStop(void) { SETUP(2); error_t e=dnsSdResponderStop(&c); /*@ assert e == NO_ERROR && c.running == 0 && s[0].state == MDNS_STATE_INIT && s[1].state == MDNS_STATE_INIT; */ }
void cycle(void) { SETUP(2); error_t a=dnsSdResponderStart(&c); error_t b=dnsSdResponderStop(&c); /*@ assert a == NO_ERROR && b == NO_ERROR && c.running == 0 && s[0].state == MDNS_STATE_INIT && s[1].state == MDNS_STATE_INIT; */ }
void nullListEmpty(void) { NetContext n; DnsSdResponderContext c; c.netContext=&n; c.numServices=0; c.services=NULL; error_t e=dnsSdResponderStart(&c); /*@ assert e == NO_ERROR && c.running == 1 && c.services == \null; */ }
void missingNetworkStart(void) { DnsSdResponderContext c; c.numServices=0; dnsSdResponderStart(&c); }
void missingNetworkStop(void) { DnsSdResponderContext c; c.numServices=0; dnsSdResponderStop(&c); }
void missingCountStart(void) { NetContext n; DnsSdResponderContext c; c.netContext=&n; dnsSdResponderStart(&c); }
void missingCountStop(void) { NetContext n; DnsSdResponderContext c; c.netContext=&n; dnsSdResponderStop(&c); }
void missingListStart(void) { NetContext n; DnsSdResponderContext c; c.netContext=&n; c.numServices=1; dnsSdResponderStart(&c); }
void missingListStop(void) { NetContext n; DnsSdResponderContext c; c.netContext=&n; c.numServices=1; dnsSdResponderStop(&c); }
void nullNetworkStart(void) { DnsSdResponderContext c; c.netContext=NULL; c.numServices=0; dnsSdResponderStart(&c); }
void nullNetworkStop(void) { DnsSdResponderContext c; c.netContext=NULL; c.numServices=0; dnsSdResponderStop(&c); }
void nullListStart(void) { NetContext n; DnsSdResponderContext c; c.netContext=&n; c.numServices=1; c.services=NULL; dnsSdResponderStart(&c); }
void nullListStop(void) { NetContext n; DnsSdResponderContext c; c.netContext=&n; c.numServices=1; c.services=NULL; dnsSdResponderStop(&c); }
void aliasRunningStart(void) { NetContext n; union { DnsSdResponderContext c; unsigned char space[sizeof(DnsSdResponderContext)+sizeof(DnsSdResponderService)]; } u; u.c.netContext=&n; u.c.numServices=1; u.c.services=(DnsSdResponderService *)&u.c.running; dnsSdResponderStart(&u.c); }
void aliasRunningStop(void) { NetContext n; union { DnsSdResponderContext c; unsigned char space[sizeof(DnsSdResponderContext)+sizeof(DnsSdResponderService)]; } u; u.c.netContext=&n; u.c.numServices=1; u.c.services=(DnsSdResponderService *)&u.c.running; dnsSdResponderStop(&u.c); }
void aliasRunningEmpty(void) { NetContext n; DnsSdResponderContext c; c.netContext=&n; c.numServices=0; c.services=(DnsSdResponderService *)&c.running; error_t e=dnsSdResponderStart(&c); /*@ assert e == NO_ERROR && c.running == 1; */ }
void mutexNull(void) { osAcquireMutex(NULL); osReleaseMutex(NULL); }
void falseStart(void) { error_t e=dnsSdResponderStart(NULL); /*@ assert negative_post: e == NO_ERROR; */ }
void falseStop(void) { error_t e=dnsSdResponderStop(NULL); /*@ assert negative_post: e == NO_ERROR; */ }
void falseMutex(void) { int x=3; osReleaseMutex(NULL); /*@ assert negative_post: x == 4; */ }
