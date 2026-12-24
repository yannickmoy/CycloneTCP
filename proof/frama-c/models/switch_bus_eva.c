#include "proof/frama-c/models/switch_bus.h"
#include <__fc_builtin.h>
/*@ ghost unsigned char proofSwitchPhyDeviceState; */
void proofSwitchWritePhy(uint8_t opcode, uint8_t phyAddr, uint8_t regAddr,
   uint16_t data)
{
   /* External-effect abstraction, not a physical board implementation. */
}
uint16_t proofSwitchReadPhy(uint8_t opcode, uint8_t phyAddr, uint8_t regAddr)
{
   /* Every register value remains possible at every read. */
   return Frama_C_interval(0, 65535);
}
