#include "core/net.h"
#include "tftp/tftp_client.h"
#include "tftp/tftp_client_misc.h"
#include "debug.h"
#if TFTP_TRACE_LEVEL >= TRACE_LEVEL_DEBUG
#error Native fixture requires the measured trace-disabled profile
#endif
#if !defined(USE_NO_RTOS)
#error Native fixture requires actual no-RTOS profile
#endif
_Static_assert(sizeof(TftpDataPacket)==4,"DATA header");
_Static_assert(sizeof(TftpErrorPacket)==4,"ERROR header");
_Static_assert(sizeof(size_t)==8,"measured LP64 profile");

#if IPV4_SUPPORT != ENABLED || IPV6_SUPPORT != ENABLED
#error Candidate IP branches require the measured dual-stack profile
#endif
_Static_assert(sizeof(Ipv4Addr)==4,"IPv4 size");
_Static_assert(sizeof(Ipv6Addr)==16,"IPv6 size");
