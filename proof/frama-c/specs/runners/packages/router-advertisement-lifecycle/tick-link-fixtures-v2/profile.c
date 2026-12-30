#include "core/net.h"
#include "ipv6/ndp_router_adv.h"
_Static_assert(IPV6_SUPPORT == ENABLED, "IPv6 enabled");
_Static_assert(NDP_ROUTER_ADV_SUPPORT == ENABLED, "Router Advertisement enabled");
_Static_assert(IPV6_ADDR_STATE_INVALID == 0, "invalid state");
_Static_assert(IPV6_ADDR_STATE_PREFERRED == 2, "preferred state");
_Static_assert(OS_SYSTICKS_TO_MS(123) == 123, "no-RTOS millisecond clock");
_Static_assert(sizeof(systime_t) == 4, "uint32 clock");
#ifdef __linux__
#error no-RTOS Linux branch must be absent
#endif
#ifdef __FreeBSD__
#error no-RTOS FreeBSD branch must be absent
#endif
