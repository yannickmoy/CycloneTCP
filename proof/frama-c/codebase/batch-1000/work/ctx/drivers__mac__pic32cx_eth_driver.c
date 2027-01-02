// EVAX: -eva-ilevel 128 -eva-split-limit 200 -eva-domains octagon
/* Generated. pic32cxEthDriver is driven through its NicDriver table, with a PHY, a switch or neither; between calls the DMA engine may
   change every descriptor word that does not hold an address. Received bytes are arbitrary. */
#include "@WORK@/ctx/driver_ctx.h"
#include <limits.h>
#include "pic32c.h"
#include "core/net.h"
#include "drivers/mac/pic32cx_eth_driver.h"
/* Peripherals: one volatile object of the vendor's register type each, so a read may return any value. */
#ifdef GMAC_REGS
static volatile __typeof__(*GMAC_REGS) proof_GMAC_REGS;
#undef GMAC_REGS
#define GMAC_REGS (&proof_GMAC_REGS)
#endif
#ifdef MCLK_REGS
static volatile __typeof__(*MCLK_REGS) proof_MCLK_REGS;
#undef MCLK_REGS
#define MCLK_REGS (&proof_MCLK_REGS)
#endif
#ifdef PORT_REGS
static volatile __typeof__(*PORT_REGS) proof_PORT_REGS;
#undef PORT_REGS
#define PORT_REGS (&proof_PORT_REGS)
#endif

#include "drivers/mac/pic32cx_eth_driver.c"
static void dma(void)
{
   int k;
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txBufferDesc) / sizeof(txBufferDesc[0])); k++) txBufferDesc[k].address = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txBufferDesc) / sizeof(txBufferDesc[0])); k++) txBufferDesc[k].status = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxBufferDesc) / sizeof(rxBufferDesc[0])); k++) rxBufferDesc[k].address = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxBufferDesc) / sizeof(rxBufferDesc[0])); k++) rxBufferDesc[k].status = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   Frama_C_make_unknown((char *) rxBuffer, sizeof(rxBuffer));
}
static NetInterface nif;
static void irqs(void)
{
   GMAC_Handler(); dma();
}
#define RX_ONCE 1
#define DRV pic32cxEthDriver
#include "@WORK@/ctx/driver_main.h"
