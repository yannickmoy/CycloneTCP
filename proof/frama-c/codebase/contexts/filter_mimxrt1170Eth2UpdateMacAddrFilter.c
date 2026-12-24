#include "drivers/mac/mimxrt1170_eth2_driver.c"
#include <__fc_builtin.h>
static NetInterface proofInterface;
void proofEvaGeneratedEntry(void) {
   Frama_C_make_unknown(&proofInterface.macAddr, sizeof(proofInterface.macAddr));
   Frama_C_make_unknown(proofInterface.macAddrFilter, sizeof(proofInterface.macAddrFilter));
   mimxrt1170Eth2UpdateMacAddrFilter(&proofInterface);
}
