/* Proof build: vendor register layout, plus bit names the driver uses (positions of the DesignWare MAC: HMC 2, HPF 10, PMTIM 3, TSIM 9). */
#include "LPC18xx.h"
#define ETHERNET_MAC_FRAME_FILTER_HMC_Msk (1UL << 2)
#define ETHERNET_MAC_FRAME_FILTER_HPF_Msk (1UL << 10)
#define ETHERNET_MAC_INTR_MASK_PMTIM_Msk (1UL << 3)
#define ETHERNET_MAC_INTR_MASK_TSIM_Msk (1UL << 9)
