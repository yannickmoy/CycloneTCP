/* Generated. mcxn94EthDriver is driven through its NicDriver table, with a PHY, a switch or neither; between calls the DMA engine may
   change every descriptor word that does not hold an address. Received bytes are arbitrary. */
#include "@WORK@/ctx/driver_ctx.h"
#include "fsl_device_registers.h"
#include "fsl_clock.h"
#include "fsl_gpio.h"
#include "fsl_port.h"
#include "fsl_reset.h"
#include "core/net.h"
#include "drivers/mac/mcxn94_eth_driver.h"
/* Peripherals: one volatile object of the vendor's register type each, so a read may return any value. */
#ifdef ENET
static volatile __typeof__(*ENET) proof_ENET;
#undef ENET
#define ENET (&proof_ENET)
#endif
#ifdef SYSCON0
static volatile __typeof__(*SYSCON0) proof_SYSCON0;
#undef SYSCON0
#define SYSCON0 (&proof_SYSCON0)
#endif

#include "drivers/mac/mcxn94_eth_driver.c"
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
   ETHERNET_IRQHandler(); dma();
}

#define DRV mcxn94EthDriver
#include "@WORK@/ctx/driver_main.h"
