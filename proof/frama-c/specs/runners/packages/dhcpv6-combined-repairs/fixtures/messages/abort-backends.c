#include <stdlib.h>
#include <stdio.h>
#include "core/net.h"
#include "ipv6/ipv6_misc.h"
error_t ipv6JoinMulticastGroup(NetInterface *i,const Ipv6Addr *a){(void)i;(void)a;fputs("EXCLUDED_MULTICAST_JOIN\n",stderr);abort();}
error_t ipv6LeaveMulticastGroup(NetInterface *i,const Ipv6Addr *a){(void)i;(void)a;fputs("EXCLUDED_MULTICAST_LEAVE\n",stderr);abort();}
