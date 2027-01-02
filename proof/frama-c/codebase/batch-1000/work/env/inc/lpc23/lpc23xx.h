/* Proof build: vendor register map, plus the bit name the driver uses (bit 30, as in the LPC17xx header). */
#include_next "lpc23xx.h"
#define PCONP_PCENET 0x40000000
#define VIC_INT_ETHERNET (1UL << 21)
#define VICVectPriority21 VICVectCntl21
