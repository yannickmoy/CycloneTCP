#include "core/net.h"
#include "ipv6/ndp_router_adv.h"
_Static_assert(IPV6_SUPPORT==ENABLED && NDP_SUPPORT==ENABLED && NDP_ROUTER_ADV_SUPPORT==ENABLED,"enabled bodies");
_Static_assert(NET_RTOS_SUPPORT==DISABLED && NDP_TRACE_LEVEL==0,"captured noRTOS trace");
