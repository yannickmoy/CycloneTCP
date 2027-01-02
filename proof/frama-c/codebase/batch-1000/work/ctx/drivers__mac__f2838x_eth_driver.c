/* Generated. f2838xEthDriver is driven through its NicDriver table, with a PHY, a switch or neither; between calls the DMA engine may
   change every descriptor word that does not hold an address. Received bytes are arbitrary. */
#include "@WORK@/ctx/driver_ctx.h"
#include "inc/hw_emac.h"
#include "inc/hw_emac_ss.h"
#include "inc/hw_ints.h"
#include "inc/hw_memmap.h"
#include "inc/hw_types.h"
#include "driverlib_cm/interrupt.h"
#include "driverlib_cm/sysctl.h"
#include "core/net.h"
#include "drivers/mac/f2838x_eth_driver.h"
/* Peripherals: one volatile object of the vendor's register type each, so a read may return any value. */

static volatile uint32_t proof_HWREG;
#undef HWREG
#define HWREG(x) (*(volatile uint32_t *) &proof_HWREG)
#include "drivers/mac/f2838x_eth_driver.c"
static void dma(void)
{
   int k;
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txDmaDesc) / sizeof(txDmaDesc[0])); k++) txDmaDesc[k].tdes1 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txDmaDesc) / sizeof(txDmaDesc[0])); k++) txDmaDesc[k].tdes2 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txDmaDesc) / sizeof(txDmaDesc[0])); k++) txDmaDesc[k].tdes3 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxDmaDesc) / sizeof(rxDmaDesc[0])); k++) rxDmaDesc[k].rdes1 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxDmaDesc) / sizeof(rxDmaDesc[0])); k++) rxDmaDesc[k].rdes2 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxDmaDesc) / sizeof(rxDmaDesc[0])); k++) rxDmaDesc[k].rdes3 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   Frama_C_make_unknown((char *) rxBuffer, sizeof(rxBuffer));
}
static NetInterface nif;
static void irqs(void)
{
   f2838xEthIrqHandler(); dma();
}

#define DRV f2838xEthDriver
#include "@WORK@/ctx/driver_main.h"
