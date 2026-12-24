#include "drivers/switch/ksz8864_driver.c"
#include <__fc_builtin.h>
static const SpiDriver proofSpiDriver = {.assertCs=proofSpiAssertCs,
 .deassertCs=proofSpiDeassertCs,.transfer=proofSpiTransfer};
static const SmiDriver proofSmiDriver = {.readPhyReg=proofSwitchReadPhy,
 .writePhyReg=proofSwitchWritePhy};
static const NicDriver proofNicDriver = {.readPhyReg=proofSwitchReadPhy,
 .writePhyReg=proofSwitchWritePhy};
void proofEvaGeneratedEntry(void)
{
 NetInterface interface;
 osMemset(&interface,0,sizeof(interface));
 interface.spiDriver=Frama_C_interval(0,1)?&proofSpiDriver:NULL;
 interface.smiDriver=Frama_C_interval(0,1)?&proofSmiDriver:NULL;
 interface.nicDriver=&proofNicDriver;
 ksz8864GetDuplexMode(&interface,Frama_C_interval(0,255));
 ksz8864GetDuplexMode(NULL,0);
 ksz8864GetDuplexMode(NULL,KSZ8864_PORT3);
}
