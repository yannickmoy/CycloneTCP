#include "core/net.h"
#include "ipv6/slaac.h"
_Static_assert(IPV6_SUPPORT==ENABLED,"IPv6 enabled");
_Static_assert(SLAAC_SUPPORT==ENABLED,"SLAAC enabled");
_Static_assert(SLAAC_TRACE_LEVEL==0,"captured trace0");
#ifndef _OS_PORT_NONE_H
#error Actual noRTOS required
#endif
