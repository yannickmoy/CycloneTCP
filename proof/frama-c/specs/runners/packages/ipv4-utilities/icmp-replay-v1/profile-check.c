#define TRACE_LEVEL ICMP_TRACE_LEVEL
#include <stddef.h>
#include <limits.h>
#include "core/net.h"
#include "ipv4/icmp.h"
#include "debug.h"
_Static_assert(IPV4_SUPPORT==ENABLED && ICMP_TRACE_LEVEL==TRACE_LEVEL_DEBUG,"Enabled ICMP debug");
_Static_assert(NET_RTOS_SUPPORT==DISABLED && sizeof(size_t)==8 && CHAR_BIT==8,"Measured noRTOS widths");
_Static_assert(sizeof(IcmpEchoMessage)==8 && sizeof(IcmpErrorMessage)==8,"Packed header sizes");
_Static_assert(_Alignof(IcmpEchoMessage)==1 && _Alignof(IcmpErrorMessage)==1,"Packed alignment");
_Static_assert(offsetof(IcmpEchoMessage,checksum)==2 && offsetof(IcmpEchoMessage,identifier)==4 && offsetof(IcmpEchoMessage,sequenceNumber)==6,"Echo accessed offsets");
_Static_assert(offsetof(IcmpErrorMessage,parameter)==4 && offsetof(IcmpErrorMessage,unused)==5 && offsetof(IcmpErrorMessage,data)==8,"Error sparse offsets");
_Static_assert(__BYTE_ORDER__==__ORDER_LITTLE_ENDIAN__,"Measured little endian");
_Static_assert(_Generic(&icmpDumpEchoMessage,void(*)(const IcmpEchoMessage*):1,default:0),"Echo prototype");
_Static_assert(_Generic(&icmpDumpErrorMessage,void(*)(const IcmpErrorMessage*):1,default:0),"Error prototype");
_Static_assert(_Generic(&osSuspendAllTasks,void(*)(void):1,default:0)&&_Generic(&osResumeAllTasks,void(*)(void):1,default:0),"Exact OS helpers");
