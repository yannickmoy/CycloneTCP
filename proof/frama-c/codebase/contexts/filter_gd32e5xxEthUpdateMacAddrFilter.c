#include "drivers/mac/gd32e5xx_eth_driver.c"
#include <__fc_builtin.h>
static NetInterface proofInterface;
void proofEvaGeneratedEntry(void) {
   Frama_C_make_unknown(&proofInterface.macAddr, sizeof(proofInterface.macAddr));
   Frama_C_make_unknown(proofInterface.macAddrFilter, sizeof(proofInterface.macAddrFilter));
   gd32e5xxEthUpdateMacAddrFilter(&proofInterface);
}
