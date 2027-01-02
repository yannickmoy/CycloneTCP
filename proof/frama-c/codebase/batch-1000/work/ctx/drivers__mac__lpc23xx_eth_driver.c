/* Generated. lpc23xxEthDriver is driven through its NicDriver table, with a PHY, a switch or neither; between calls the DMA engine may
   change every descriptor word that does not hold an address. Received bytes are arbitrary. */
#include "@WORK@/ctx/driver_ctx.h"
#include "lpc23xx.h"
#include "core/net.h"
#include "drivers/mac/lpc23xx_eth_driver.h"
/* Peripherals: one volatile object of the vendor's register type each, so a read may return any value. */


#include "@WORK@/ctx/extra/lpc23xx_eth_driver.h"
#include "drivers/mac/lpc23xx_eth_driver.c"
static void dma(void)
{
   int k;
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txDesc) / sizeof(txDesc[0])); k++) txDesc[k].control = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txStatus) / sizeof(txStatus[0])); k++) txStatus[k].info = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxDesc) / sizeof(rxDesc[0])); k++) rxDesc[k].control = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxStatus) / sizeof(rxStatus[0])); k++) rxStatus[k].info = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxStatus) / sizeof(rxStatus[0])); k++) rxStatus[k].hashCrc = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   Frama_C_make_unknown((char *) rxBuffer, sizeof(rxBuffer));
}
static NetInterface nif;
static void irqs(void)
{
   lpc23xxEthIrqHandler(); dma();
}

#define DRV lpc23xxEthDriver
#include "@WORK@/ctx/driver_main.h"
