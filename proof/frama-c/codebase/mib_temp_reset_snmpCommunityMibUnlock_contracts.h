#ifndef PROOF_SNMPCOMMUNITYMIBUNLOCK_CONTRACTS_H
#define PROOF_SNMPCOMMUNITYMIBUNLOCK_CONTRACTS_H
#include "core/net.h"
#include "mibs/snmp_community_mib_module.h"
#include "mibs/snmp_community_mib_impl.h"
/*@
   terminates \true;
   exits \false;
   assigns ((char *)&snmpCommunityMibBase.tempCommunity)[0..sizeof(snmpCommunityMibBase.tempCommunity)-1] \from \nothing;
   ensures \initialized((char *)&snmpCommunityMibBase.tempCommunity+(0..sizeof(snmpCommunityMibBase.tempCommunity)-1));
   ensures \forall integer k; 0<=k<sizeof(snmpCommunityMibBase.tempCommunity) ==> ((char *)&snmpCommunityMibBase.tempCommunity)[k]==0;
*/
void snmpCommunityMibUnlock(void);
#endif
