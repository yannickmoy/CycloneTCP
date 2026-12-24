#include "drivers/mac/at32f4xx_eth_driver.c"
#include <__fc_builtin.h>
static NetInterface proofInterface;
void proofEvaGeneratedEntry(void) {
   Frama_C_make_unknown(&proofInterface.macAddr, sizeof(proofInterface.macAddr));
   Frama_C_make_unknown(proofInterface.macAddrFilter, sizeof(proofInterface.macAddrFilter));
   at32f4xxEthUpdateMacAddrFilter(&proofInterface);
}
