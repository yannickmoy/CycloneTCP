#include <stddef.h>
#include <limits.h>
#include "core/net.h"
#include "core/net_mem.h"
#include "ipv4/arp_cache.h"
#include "debug.h"
_Static_assert(IPV4_SUPPORT==ENABLED && ETH_SUPPORT==ENABLED,"Actual ARP body enabled");
_Static_assert(NET_RTOS_SUPPORT==DISABLED && NET_MEM_POOL_SUPPORT==DISABLED,"Measured backend");
_Static_assert(MEM_TRACE_LEVEL<TRACE_LEVEL_DEBUG,"Original cleanup contract profile");
_Static_assert(sizeof(size_t)==8 && sizeof(uint_t)==4 && CHAR_BIT==8,"Measured widths");
_Static_assert(ARP_MAX_PENDING_PACKETS>=1,"Source table bound");
_Static_assert(_Generic(&((ArpCacheEntry*)0)->queueSize,uint_t*:1,default:0),"Counter type");
_Static_assert(_Generic(&arpFlushQueuedPackets,void(*)(NetInterface*,ArpCacheEntry*):1,default:0),"Target prototype");
_Static_assert(_Generic(&netBufferFree,void(*)(NetBuffer*):1,default:0),"Free helper prototype");
_Static_assert(_Generic(&netBufferSetLength,error_t(*)(NetBuffer*,size_t):1,default:0),"Length helper prototype");
#if defined(ARP_CHANGE_STATE_HOOK) || defined(__linux__) || defined(__FreeBSD__) || defined(_WIN32)
#error Unmeasured hook or host clock backend
#endif
#ifndef _OS_PORT_NONE_H
#error Wrong OS backend
#endif
