/* SNMPv3 with every authentication and privacy protocol, in addition to the v1 and v2c support of the campaign profile. */
#define SNMP_V3_SUPPORT ENABLED
#define SNMP_AES_SUPPORT ENABLED
#ifndef PROOF_WP
#include <stddef.h>
#define osStrlen evaStrlen
size_t evaStrlen(const char *s);
#endif
