#include "drivers/mac/stm32h7rsxx_eth_driver.c"
#include <__fc_builtin.h>
static NetInterface proofInterface;
void proofEvaGeneratedEntry(void) {
   Frama_C_make_unknown(&proofInterface.macAddr, sizeof(proofInterface.macAddr));
   Frama_C_make_unknown(proofInterface.macAddrFilter, sizeof(proofInterface.macAddrFilter));
   Frama_C_make_unknown(&proofInterface.promiscuous, sizeof(proofInterface.promiscuous));
   Frama_C_make_unknown(&proofInterface.acceptAllMulticast, sizeof(proofInterface.acceptAllMulticast));
   stm32h7rsxxEthUpdateMacAddrFilter(&proofInterface);
}
