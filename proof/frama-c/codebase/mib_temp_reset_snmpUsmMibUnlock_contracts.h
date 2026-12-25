#ifndef PROOF_SNMPUSMMIBUNLOCK_CONTRACTS_H
#define PROOF_SNMPUSMMIBUNLOCK_CONTRACTS_H
#include "core/net.h"
#include "mibs/snmp_usm_mib_module.h"
#include "mibs/snmp_usm_mib_impl.h"
/*@
   terminates \true;
   exits \false;
   assigns ((char *)&snmpUsmMibBase.tempUser)[0..sizeof(snmpUsmMibBase.tempUser)-1] \from \nothing;
   ensures \initialized((char *)&snmpUsmMibBase.tempUser+(0..sizeof(snmpUsmMibBase.tempUser)-1));
   ensures \forall integer k; 0<=k<sizeof(snmpUsmMibBase.tempUser) ==> ((char *)&snmpUsmMibBase.tempUser)[k]==0;
*/
void snmpUsmMibUnlock(void);
#endif
