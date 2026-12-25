#ifndef PROOF_SNMPVACMMIBUNLOCK_CONTRACTS_H
#define PROOF_SNMPVACMMIBUNLOCK_CONTRACTS_H
#include "core/net.h"
#include "mibs/snmp_vacm_mib_module.h"
#include "mibs/snmp_vacm_mib_impl.h"
/*@
   terminates \true;
   exits \false;
   assigns ((char *)&snmpVacmMibBase.tempGroupEntry)[0..sizeof(snmpVacmMibBase.tempGroupEntry)-1] \from \nothing;
   assigns ((char *)&snmpVacmMibBase.tempAccessEntry)[0..sizeof(snmpVacmMibBase.tempAccessEntry)-1] \from \nothing;
   assigns ((char *)&snmpVacmMibBase.tempViewEntry)[0..sizeof(snmpVacmMibBase.tempViewEntry)-1] \from \nothing;
   ensures \initialized((char *)&snmpVacmMibBase.tempGroupEntry+(0..sizeof(snmpVacmMibBase.tempGroupEntry)-1));
   ensures \forall integer k; 0<=k<sizeof(snmpVacmMibBase.tempGroupEntry) ==> ((char *)&snmpVacmMibBase.tempGroupEntry)[k]==0;
   ensures \initialized((char *)&snmpVacmMibBase.tempAccessEntry+(0..sizeof(snmpVacmMibBase.tempAccessEntry)-1));
   ensures \forall integer k; 0<=k<sizeof(snmpVacmMibBase.tempAccessEntry) ==> ((char *)&snmpVacmMibBase.tempAccessEntry)[k]==0;
   ensures \initialized((char *)&snmpVacmMibBase.tempViewEntry+(0..sizeof(snmpVacmMibBase.tempViewEntry)-1));
   ensures \forall integer k; 0<=k<sizeof(snmpVacmMibBase.tempViewEntry) ==> ((char *)&snmpVacmMibBase.tempViewEntry)[k]==0;
*/
void snmpVacmMibUnlock(void);
#endif
