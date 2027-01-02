/* Generated. rm57EthDriver is driven through its NicDriver table, with a PHY, a switch or neither; between calls the DMA engine may
   change every descriptor word that does not hold an address. Received bytes are arbitrary. */
#include "@WORK@/ctx/driver_ctx.h"
#include "hl_hw_reg_access.h"
#include "hl_hw_emac.h"
#include "hl_hw_emac_ctrl.h"
#include "hl_hw_mdio.h"
#include "hl_gio.h"
#include "hl_sys_vim.h"
#include "core/net.h"
#include "drivers/mac/rm57_eth_driver.h"
#define MDIO_INPUT_CLK 75000000
#define MDIO_OUTPUT_CLK 1000000
/* Peripherals: one volatile object of the vendor's register type each, so a read may return any value. */

static volatile uint32_t proof_HWREG;
#undef HWREG
#define HWREG(x) (*(volatile uint32_t *) &proof_HWREG)
#include "@WORK@/ctx/extra/rm57_eth_driver.h"
#include "drivers/mac/rm57_eth_driver.c"
PROOF_AFTER
static void dma(void)
{
   int k;
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txBufferDesc) / sizeof(txBufferDesc[0])); k++) txBufferDesc[k].word2 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txBufferDesc) / sizeof(txBufferDesc[0])); k++) txBufferDesc[k].word3 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxBufferDesc) / sizeof(rxBufferDesc[0])); k++) rxBufferDesc[k].word2 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxBufferDesc) / sizeof(rxBufferDesc[0])); k++) rxBufferDesc[k].word3 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   Frama_C_make_unknown((char *) rxBuffer, sizeof(rxBuffer));
}
static NetInterface nif;
static void irqs(void)
{
   rm57EthTxIrqHandler(); dma();
   rm57EthRxIrqHandler(); dma();
}

#define DRV rm57EthDriver
#include "@WORK@/ctx/driver_main.h"
