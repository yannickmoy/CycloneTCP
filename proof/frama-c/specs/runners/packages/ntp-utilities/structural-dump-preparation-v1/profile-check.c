#include "core/net.h"
#include "ntp/ntp_debug.h"
#include "sntp/sntp_client_misc.h"
#include <stddef.h>
_Static_assert(NTP_TRACE_LEVEL == TRACE_LEVEL_DEBUG, "Measured tracing is enabled");
_Static_assert(NET_RTOS_SUPPORT == DISABLED, "Actual no-RTOS backend");
_Static_assert(SNTP_CLIENT_SUPPORT == ENABLED, "Ordinary SNTP callers present");
_Static_assert(IPV4_SUPPORT == ENABLED && IPV6_SUPPORT == ENABLED, "Both IP families");
_Static_assert(sizeof(size_t)==8 && sizeof(uint_t)==4 && sizeof(uint32_t)==4, "Measured x86_64 widths");
_Static_assert(sizeof(NtpHeader)==48 && sizeof(NtpExtension)==4 && sizeof(NtpTimestamp)==8, "Exact packed wire extents");
_Static_assert(offsetof(NtpExtension,length)==2 && offsetof(NtpHeader,poll)==2 && offsetof(NtpHeader,precision)==3, "Reached field offsets");
_Static_assert(_Generic(((NtpHeader*)0)->poll,uint8_t:1,default:0), "Poll is an unsigned byte");
_Static_assert(__BYTE_ORDER__==__ORDER_LITTLE_ENDIAN__, "Explicit structural length byte-swap predicates");

_Static_assert(sizeof(NtpNtsAeadExtension)==8, "Structural header extent");
_Static_assert(NTP_EXTENSION_TYPE_NTS_AEAD==0x0404, "Endian invariant structural type");
