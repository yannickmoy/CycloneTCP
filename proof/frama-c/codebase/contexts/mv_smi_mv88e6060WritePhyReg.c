#include "drivers/switch/mv88e6060_driver.c"
#include <__fc_builtin.h>
static const SmiDriver proofSmiDriver={.readPhyReg=proofSwitchReadPhy,
 .writePhyReg=proofSwitchWritePhy};
static const NicDriver proofNicDriver={.readPhyReg=proofSwitchReadPhy,
 .writePhyReg=proofSwitchWritePhy};
void proofEvaGeneratedEntry(void)
{
 NetInterface interface;
 /* Only the fields used by these SMI accessors are initialized. */
 interface.smiDriver=Frama_C_interval(0,1)?&proofSmiDriver:NULL;
 interface.nicDriver=&proofNicDriver;
 interface.phyAddr=Frama_C_interval(0,255);
 mv88e6060WritePhyReg(&interface,Frama_C_interval(0,255),Frama_C_interval(0,255),Frama_C_interval(0,65535));
 mv88e6060WritePhyReg(NULL,0,Frama_C_interval(0,255),Frama_C_interval(0,65535));
 mv88e6060WritePhyReg(NULL,255,Frama_C_interval(0,255),Frama_C_interval(0,65535));
}
