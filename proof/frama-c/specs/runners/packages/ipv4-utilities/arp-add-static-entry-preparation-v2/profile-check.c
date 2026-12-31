#include <stddef.h>
#include <limits.h>
#include "core/net.h"
#include "core/net_mem.h"
#include "ipv4/arp_cache.h"
#include "ipv4/ipv4_misc.h"
#include "core/ethernet.h"
#include "core/nic.h"
#include "debug.h"
_Static_assert(IPV4_SUPPORT==ENABLED && ETH_SUPPORT==ENABLED,"Actual ARP body enabled");
_Static_assert(NET_RTOS_SUPPORT==DISABLED && NET_MEM_POOL_SUPPORT==DISABLED,"Measured backend");
_Static_assert(MEM_TRACE_LEVEL<TRACE_LEVEL_DEBUG,"Original cleanup contract profile");
_Static_assert(sizeof(size_t)==8 && sizeof(uint_t)==4 && CHAR_BIT==8,"Measured widths");
_Static_assert(ARP_CACHE_SIZE>=1 && ARP_MAX_PENDING_PACKETS>=1,"Source table bound");
_Static_assert(_Generic(&((ArpCacheEntry*)0)->queueSize,uint_t*:1,default:0),"Counter type");
_Static_assert(_Generic(&arpAddStaticEntry,error_t(*)(NetInterface*,Ipv4Addr,const MacAddr*):1,default:0),"Target static-add prototype");
_Static_assert(_Generic(&netBufferFree,void(*)(NetBuffer*):1,default:0),"Free helper prototype");
_Static_assert(_Generic(&netBufferSetLength,error_t(*)(NetBuffer*,size_t):1,default:0),"Length helper prototype");
#if defined(ARP_CHANGE_STATE_HOOK) || defined(__linux__) || defined(__FreeBSD__) || defined(_WIN32)
#error Unmeasured hook or host clock backend
#endif
#ifndef _OS_PORT_NONE_H
#error Wrong OS backend
#endif

#ifndef USE_NO_RTOS
#error Canonical clock guard not satisfied
#endif
_Static_assert(_Generic(&osGetSystemTime,systime_t(*)(void):1,default:0),"Clock prototype");
_Static_assert(_Generic(&systemTicks,volatile systime_t*:1,default:0),"Actual volatile clock object");
_Static_assert(sizeof(systime_t)==4,"Clock width");
_Static_assert(OS_SYSTICKS_TO_MS(123)==123,"Measured conversion sample; macro spelling separately checked");

_Static_assert(_Generic(&arpEnable,error_t(*)(NetInterface*,bool_t):1,default:0),"Related ARP API prototype, not an ordinary caller claim");
_Static_assert(_Generic(&netLock,void(*)(NetContext*):1,default:0),"Actual lock prototype");
_Static_assert(_Generic(&netUnlock,void(*)(NetContext*):1,default:0),"Actual unlock prototype");

_Static_assert(_Generic(&((NetInterface*)0)->enableArp,bool_t*:1,default:0),"Actual enable field type");
_Static_assert(sizeof(bool_t)==4 && (bool_t)7==7 && (bool_t)-3==-3,"Measured nonnormalized signed flag");

_Static_assert(ETH_PORT_TAGGING_SUPPORT==ENABLED && ETH_VLAN_SUPPORT==ENABLED && ETH_VMAN_SUPPORT==ENABLED,"Retain measured tagging paths");
_Static_assert(IPV4_STATS_SUPPORT==ENABLED,"Retain actual statistics");
_Static_assert(NIC_TRACE_LEVEL<TRACE_LEVEL_DEBUG && ETH_TRACE_LEVEL<TRACE_LEVEL_DEBUG,"Measured logging profile, no override");
_Static_assert(_Generic(&ethSendFrame,error_t(*)(NetInterface*,const MacAddr*,uint16_t,NetBuffer*,size_t,NetTxAncillary*):1,default:0),"Ethernet ABI");
_Static_assert(_Generic(&nicSendPacket,error_t(*)(NetInterface*,const NetBuffer*,size_t,NetTxAncillary*):1,default:0),"NIC ABI");
_Static_assert(_Generic(&ipv4UpdateOutStats,void(*)(NetInterface*,Ipv4Addr,size_t):1,default:0),"Stats ABI");
