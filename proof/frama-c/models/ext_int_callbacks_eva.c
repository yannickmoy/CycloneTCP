#include "proof/frama-c/models/ext_int_callbacks.h"
/* Eva abstraction for callbacks whose only permitted effect is on unobserved
 * hardware-token state. No production backend is replaced or verified here.
 */
void proofExtIntEnableIrq(void) {}
void proofExtIntDisableIrq(void) {}
