/* Assumed board bus interface for the union/bitfield diagnostic profiles.
 * Named callbacks preserve ordinary C storage and allocation lifetimes. Device
 * effects are represented by ghost tokens. There is no physical controller,
 * DMA, interrupt, protocol or polling-progress proof in this abstraction.
 */
#ifndef PROOF_SWITCH_BUS_H
#define PROOF_SWITCH_BUS_H
#include "proof/frama-c/models/spi_callbacks.h"
/*@ ghost extern unsigned char proofSwitchPhyDeviceState; */
/*@ terminates \true; exits \false;
    assigns proofSwitchPhyDeviceState;
    allocates \nothing; frees \nothing;
*/
void proofSwitchWritePhy(uint8_t opcode, uint8_t phyAddr, uint8_t regAddr,
   uint16_t data);
/*@ terminates \true; exits \false;
    assigns proofSwitchPhyDeviceState, \result;
    allocates \nothing; frees \nothing;
*/
uint16_t proofSwitchReadPhy(uint8_t opcode, uint8_t phyAddr, uint8_t regAddr);

/*@
 predicate proofSwitchSpiReady{L}(NetInterface *interface) =
   \valid_read(interface) && \initialized(&interface->spiDriver) &&
   (interface->spiDriver != \null ==>
     \valid_read(interface->spiDriver) &&
     \initialized(&interface->spiDriver->assertCs) &&
     \initialized(&interface->spiDriver->deassertCs) &&
     \initialized(&interface->spiDriver->transfer) &&
     interface->spiDriver->assertCs == proofSpiAssertCs &&
     interface->spiDriver->deassertCs == proofSpiDeassertCs &&
     interface->spiDriver->transfer == proofSpiTransfer);

 predicate proofSwitchBusReady{L}(NetInterface *interface) =
   proofSwitchSpiReady(interface) &&
   (interface->spiDriver == \null ==>
     \initialized(&interface->smiDriver) &&
     (interface->smiDriver != \null ?
       (\valid_read(interface->smiDriver) &&
        \initialized(&interface->smiDriver->readPhyReg) &&
        \initialized(&interface->smiDriver->writePhyReg) &&
        interface->smiDriver->readPhyReg == proofSwitchReadPhy &&
        interface->smiDriver->writePhyReg == proofSwitchWritePhy) :
       (\initialized(&interface->nicDriver) &&
        \valid_read(interface->nicDriver) &&
        \initialized(&interface->nicDriver->readPhyReg) &&
        \initialized(&interface->nicDriver->writePhyReg) &&
        interface->nicDriver->readPhyReg == proofSwitchReadPhy &&
        interface->nicDriver->writePhyReg == proofSwitchWritePhy)));
*/
#define FRAMAC_SWITCH_BUS_MODEL 1
#endif
