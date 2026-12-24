#include "drivers/switch/ksz8563_driver.c"
#include <__fc_builtin.h>
static const SpiDriver proofSpiDriver = {
 .assertCs=proofSpiAssertCs, .deassertCs=proofSpiDeassertCs, .transfer=proofSpiTransfer
};
void proofEvaGeneratedEntry(uint16_t address, uint32_t data) {
 NetInterface interface;
 osMemset(&interface, 0, sizeof(interface));
 interface.spiDriver = Frama_C_interval(0,1) ? &proofSpiDriver : NULL;
 ksz8563WriteSwitchReg32(&interface, address, data);
}
