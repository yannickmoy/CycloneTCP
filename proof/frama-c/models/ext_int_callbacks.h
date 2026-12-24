/* Explicit external interrupt-controller contract. No concrete application
 * ExtIntDriver is present in the supplied repositories. These named callbacks
 * may change only the abstract device token, return normally, and preserve C
 * storage and lifetimes. ISR execution/concurrency and real MMIO are not modeled.
 * An application backend with software state writes needs a wider contract.
 */
#ifndef PROOF_EXT_INT_CALLBACKS_H
#define PROOF_EXT_INT_CALLBACKS_H
#include "core/net.h"
/*@ ghost extern unsigned char proofExtIntDeviceState; */
/*@ terminates \true; exits \false;
    assigns proofExtIntDeviceState;
    allocates \nothing; frees \nothing;
*/
void proofExtIntEnableIrq(void);
/*@ terminates \true; exits \false;
    assigns proofExtIntDeviceState;
    allocates \nothing; frees \nothing;
*/
void proofExtIntDisableIrq(void);
#define FRAMAC_EXT_INT_CALLBACK_MODEL 1
#endif
