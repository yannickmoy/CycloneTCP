/* Proof build: vendor register layout, plus bit names the driver uses (positions as in the vendor's clkpwr driver and LPC178x manual). */
#include "LPC177x_8x.h"
#define PCONP_PCENET (1UL << 30)
#define PCONP_PCGPIO (1UL << 15)
#define IOCON_FUNC_1 (1UL << 0)
#define IOCON_MODE_PULL_UP (2UL << 3)
#define IOCON_SLEW (1UL << 9)
