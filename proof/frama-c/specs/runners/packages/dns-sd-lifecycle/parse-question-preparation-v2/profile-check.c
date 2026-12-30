#include "core/net.h"
#include "dns_sd/dns_sd_responder_misc.h"
#include <stddef.h>
#if defined(_CPU_BIG_ENDIAN)
#error This candidate requires the measured little-endian swapInt16 profile
#endif
_Static_assert(sizeof(uint16_t)==2, "uint16 width");
_Static_assert(DNS_RR_CLASS_IN==1 && DNS_RR_CLASS_ANY==255, "class constants");
_Static_assert(MDNS_QCLASS_QU==0x8000, "QU flag");
_Static_assert(sizeof(DnsQuestion)==4 && offsetof(DnsQuestion,qtype)==0 && offsetof(DnsQuestion,qclass)==2, "packed question layout");
_Static_assert(sizeof(((MdnsMessage*)0)->sharedRecordCount)==sizeof(uint_t), "counter type width");
