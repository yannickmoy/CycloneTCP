#include "core/net.h"
#include "dns_sd/dns_sd_responder_misc.h"
#include <stddef.h>
#if defined(_CPU_BIG_ENDIAN)
#error Expected measured little-endian helper profile
#endif
_Static_assert(DNS_SD_RESPONDER_SUPPORT==ENABLED && MDNS_RESPONDER_SUPPORT==ENABLED && NET_RTOS_SUPPORT==DISABLED,"profile");
_Static_assert(sizeof(uint_t)==4 && sizeof(uint16_t)==2,"counter widths");
_Static_assert(sizeof(DnsHeader)==12 && sizeof(DnsResourceRecord)==10 && offsetof(DnsResourceRecord,rdata)==10,"wire layout");
_Static_assert(DNS_RR_CLASS_IN==1 && DNS_RR_TYPE_TXT==16 && DNS_RR_TYPE_SRV==33 && TRUE==1,"comparison constants");
_Static_assert(sizeof(((DnsSdResponderContext*)0)->numServices)==sizeof(uint_t),"live count type");

_Static_assert(MDNS_CLIENT_SUPPORT==ENABLED && DNS_STATE_NONE==0,"ordinary response cache profile");
