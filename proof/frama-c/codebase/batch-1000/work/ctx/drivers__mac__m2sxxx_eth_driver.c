/* Generated. m2sxxxEthDriver is driven through its NicDriver table, with a PHY, a switch or neither; between calls the DMA engine may
   change every descriptor word that does not hold an address. Received bytes are arbitrary. */
#include "@WORK@/ctx/driver_ctx.h"
#include "m2sxxx.h"
#include "core/net.h"
#include "drivers/mac/m2sxxx_eth_driver.h"
/* Peripherals: one volatile object of the vendor's register type each, so a read may return any value. */
#ifdef MAC
static volatile __typeof__(*MAC) proof_MAC;
#undef MAC
#define MAC (&proof_MAC)
#endif
#ifdef SYSREG
static volatile __typeof__(*SYSREG) proof_SYSREG;
#undef SYSREG
#define SYSREG (&proof_SYSREG)
#endif

#include "drivers/mac/m2sxxx_eth_driver.c"
static void dma(void)
{
   int k;
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txDmaDesc) / sizeof(txDmaDesc[0])); k++) txDmaDesc[k].size = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxDmaDesc) / sizeof(rxDmaDesc[0])); k++) rxDmaDesc[k].size = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   Frama_C_make_unknown((char *) rxBuffer, sizeof(rxBuffer));
}
static NetInterface nif;
static void irqs(void)
{
   EthernetMAC_IRQHandler(); dma();
}

#define DRV m2sxxxEthDriver
#include "@WORK@/ctx/driver_main.h"
