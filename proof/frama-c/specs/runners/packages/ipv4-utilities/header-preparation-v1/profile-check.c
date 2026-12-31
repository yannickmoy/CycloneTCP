#define TRACE_LEVEL IPV4_TRACE_LEVEL
#include <stddef.h>
#include <limits.h>
#include "core/net.h"
#include "ipv4/ipv4.h"
#include "debug.h"
_Static_assert(IPV4_SUPPORT==ENABLED && IPV4_TRACE_LEVEL==TRACE_LEVEL_DEBUG,"Explicit enabled IPv4 debug profile");
_Static_assert(NET_RTOS_SUPPORT==DISABLED,"Measured no-RTOS profile");
_Static_assert(sizeof(Ipv4Header)==20 && _Alignof(Ipv4Header)==1,"Packed fixed prefix");
_Static_assert(sizeof(Ipv4Addr)==4 && sizeof(size_t)==8 && CHAR_BIT==8,"Measured widths");
_Static_assert(offsetof(Ipv4Header,typeOfService)==1 && offsetof(Ipv4Header,totalLength)==2 && offsetof(Ipv4Header,srcAddr)==12 && offsetof(Ipv4Header,destAddr)==16,"Reached field offsets");
_Static_assert(__BYTE_ORDER__==__ORDER_LITTLE_ENDIAN__,"Measured little endian");
_Static_assert(_Generic(&ipv4DumpHeader,void(*)(const Ipv4Header*):1,default:0),"Target prototype");
_Static_assert(_Generic(&ipv4AddrToString,char_t*(*)(Ipv4Addr,char_t*):1,default:0),"Formatter prototype");
