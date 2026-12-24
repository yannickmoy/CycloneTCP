#ifndef PROOF_STM32F4_PHY_H
#define PROOF_STM32F4_PHY_H
#include "stm32f4xx.h"
#include "proof/frama-c/models/mmio32.h"
/*@ volatile ETH->MACMIIAR reads proofMmioRead32 writes proofMmioWrite32; */
/*@ volatile ETH->MACMIIDR reads proofMmioRead32; */
#define FRAMAC_STM32F4_PHY_MODEL 1
#endif
