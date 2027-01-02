/* Generated. pic32mzEthDriver is driven through its NicDriver table, with a PHY, a switch or neither; between calls the DMA engine may
   change every descriptor word that does not hold an address. Received bytes are arbitrary. */
#include "@WORK@/ctx/driver_ctx.h"
#include <p32xxxx.h>
#include <sys/kmem.h>
#include "core/net.h"
#include "drivers/mac/pic32mz_eth_driver.h"
/* Peripherals: one volatile object of the vendor's register type each, so a read may return any value. */


#include "@WORK@/ctx/extra/pic32mz_eth_driver.h"
#include "drivers/mac/pic32mz_eth_driver.c"
static void dma(void)
{
   int k;
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txBufferDesc) / sizeof(txBufferDesc[0])); k++) txBufferDesc[k].control = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txBufferDesc) / sizeof(txBufferDesc[0])); k++) txBufferDesc[k].status1 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txBufferDesc) / sizeof(txBufferDesc[0])); k++) txBufferDesc[k].status2 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxBufferDesc) / sizeof(rxBufferDesc[0])); k++) rxBufferDesc[k].control = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxBufferDesc) / sizeof(rxBufferDesc[0])); k++) rxBufferDesc[k].status1 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxBufferDesc) / sizeof(rxBufferDesc[0])); k++) rxBufferDesc[k].status2 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   Frama_C_make_unknown((char *) rxBuffer, sizeof(rxBuffer));
}
static NetInterface nif;
static void irqs(void)
{
   pic32mzEthIrqHandler(); dma();
}

#define DRV pic32mzEthDriver
#include "@WORK@/ctx/driver_main.h"
