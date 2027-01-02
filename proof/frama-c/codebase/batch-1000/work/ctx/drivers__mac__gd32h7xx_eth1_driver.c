/* Generated. gd32h7xxEth1Driver is driven through its NicDriver table, with a PHY, a switch or neither; between calls the DMA engine may
   change every descriptor word that does not hold an address. Received bytes are arbitrary. */
#include "@WORK@/ctx/driver_ctx.h"
#include "gd32h7xx.h"
#include "core/net.h"
#include "drivers/mac/gd32h7xx_eth1_driver.h"
/* Peripherals: one volatile object of the vendor's register type each, so a read may return any value. */

static volatile uint32_t proof_REG32;
#undef REG32
#define REG32(x) (*(volatile uint32_t *) &proof_REG32)
#include "drivers/mac/gd32h7xx_eth1_driver.c"
static void dma(void)
{
   int k;
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txDmaDesc) / sizeof(txDmaDesc[0])); k++) txDmaDesc[k].tdes0 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txDmaDesc) / sizeof(txDmaDesc[0])); k++) txDmaDesc[k].tdes1 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txDmaDesc) / sizeof(txDmaDesc[0])); k++) txDmaDesc[k].tdes4 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txDmaDesc) / sizeof(txDmaDesc[0])); k++) txDmaDesc[k].tdes5 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txDmaDesc) / sizeof(txDmaDesc[0])); k++) txDmaDesc[k].tdes6 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txDmaDesc) / sizeof(txDmaDesc[0])); k++) txDmaDesc[k].tdes7 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxDmaDesc) / sizeof(rxDmaDesc[0])); k++) rxDmaDesc[k].rdes0 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxDmaDesc) / sizeof(rxDmaDesc[0])); k++) rxDmaDesc[k].rdes1 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxDmaDesc) / sizeof(rxDmaDesc[0])); k++) rxDmaDesc[k].rdes4 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxDmaDesc) / sizeof(rxDmaDesc[0])); k++) rxDmaDesc[k].rdes5 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxDmaDesc) / sizeof(rxDmaDesc[0])); k++) rxDmaDesc[k].rdes6 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxDmaDesc) / sizeof(rxDmaDesc[0])); k++) rxDmaDesc[k].rdes7 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   Frama_C_make_unknown((char *) rxBuffer, sizeof(rxBuffer));
}
static NetInterface nif;
static void irqs(void)
{
   ENET0_IRQHandler(); dma();
}

#define DRV gd32h7xxEth1Driver
#include "@WORK@/ctx/driver_main.h"
