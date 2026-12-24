/* Explicitly assumed SPI environment, selected only by diagnostic profiles.
 * No concrete SPI descriptor exists in this repository. These callbacks may
 * affect the abstract device token, but preserve ordinary C memory and object
 * lifetimes. Implementations with software/DMA writes need a wider contract.
 * No MMIO refinement, hardware correctness, or actual SPI backend is proved.
 */
#ifndef PROOF_SPI_CALLBACKS_H
#define PROOF_SPI_CALLBACKS_H
#include "core/net.h"
/*@ ghost extern unsigned char proofSpiDeviceState; */
/*@ terminates \true; exits \false;
    assigns proofSpiDeviceState;
    allocates \nothing; frees \nothing;
*/
void proofSpiAssertCs(void);
/*@ terminates \true; exits \false;
    assigns proofSpiDeviceState;
    allocates \nothing; frees \nothing;
*/
void proofSpiDeassertCs(void);
/*@ terminates \true; exits \false;
    assigns proofSpiDeviceState, \result;
    allocates \nothing; frees \nothing;
*/
uint8_t proofSpiTransfer(uint8_t data);
#define FRAMAC_SPI_CALLBACK_MODEL 1
#endif
