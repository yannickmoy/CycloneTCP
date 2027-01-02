// LINK: mibs/snmp_mpd_mib_module.c
#include "core/net.h"
#include "mibs/mib_common.h"
#include "mibs/snmp_mpd_mib_module.h"
#include "mibs/snmp_mpd_mib_impl.h"
void eva_main(void) { snmpMpdMibInit(); snmpMpdMibLoad(NULL); snmpMpdMibLock(); snmpMpdMibUnlock(); snmpMpdMibUnload(NULL); }
