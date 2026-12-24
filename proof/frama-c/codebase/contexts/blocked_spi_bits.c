#include "drivers/eth/enc28j60_driver.c"
static const SpiDriver proofSpiDriver = {
   .assertCs = proofSpiAssertCs,
   .deassertCs = proofSpiDeassertCs,
   .transfer = proofSpiTransfer
};
void proofEvaGeneratedEntry(uint16_t address, uint16_t mask)
{
   NetInterface interface;
   osMemset(&interface, 0, sizeof(interface));
   interface.spiDriver = &proofSpiDriver;
   enc28j60SetBit(&interface, address, mask);
   enc28j60ClearBit(&interface, address, mask);
}
