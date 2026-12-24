#ifndef PROOF_AT32F4_PHY_H
#define PROOF_AT32F4_PHY_H
#include "at32f403a_407.h"
#include "proof/frama-c/models/mmio32.h"
/*@ volatile EMAC->miiaddr reads proofMmioRead32 writes proofMmioWrite32; */
/*@ volatile EMAC->miidt reads proofMmioRead32; */
#define FRAMAC_AT32F4_PHY_MODEL 1
#endif
