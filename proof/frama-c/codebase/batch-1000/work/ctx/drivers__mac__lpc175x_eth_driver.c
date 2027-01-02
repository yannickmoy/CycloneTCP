/* Generated. lpc175xEthDriver is driven through its NicDriver table, with a PHY, a switch or neither; between calls the DMA engine may
   change every descriptor word that does not hold an address. Received bytes are arbitrary. */
#include "@WORK@/ctx/driver_ctx.h"
#include "lpc17xx.h"
#include "core/net.h"
#include "drivers/mac/lpc175x_eth_driver.h"
/* Peripherals: one volatile object of the vendor's register type each, so a read may return any value. */
#ifdef LPC175X_ETH_MDC_GPIO
static volatile __typeof__(*LPC175X_ETH_MDC_GPIO) proof_LPC175X_ETH_MDC_GPIO;
#undef LPC175X_ETH_MDC_GPIO
#define LPC175X_ETH_MDC_GPIO (&proof_LPC175X_ETH_MDC_GPIO)
#endif
#ifdef LPC175X_ETH_MDIO_GPIO
static volatile __typeof__(*LPC175X_ETH_MDIO_GPIO) proof_LPC175X_ETH_MDIO_GPIO;
#undef LPC175X_ETH_MDIO_GPIO
#define LPC175X_ETH_MDIO_GPIO (&proof_LPC175X_ETH_MDIO_GPIO)
#endif
#ifdef LPC_EMAC
static volatile __typeof__(*LPC_EMAC) proof_LPC_EMAC;
#undef LPC_EMAC
#define LPC_EMAC (&proof_LPC_EMAC)
#endif
#ifdef LPC_PINCON
static volatile __typeof__(*LPC_PINCON) proof_LPC_PINCON;
#undef LPC_PINCON
#define LPC_PINCON (&proof_LPC_PINCON)
#endif
#ifdef LPC_SC
static volatile __typeof__(*LPC_SC) proof_LPC_SC;
#undef LPC_SC
#define LPC_SC (&proof_LPC_SC)
#endif

#include "drivers/mac/lpc175x_eth_driver.c"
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
   ENET_IRQHandler(); dma();
}

#define DRV lpc175xEthDriver
#include "@WORK@/ctx/driver_main.h"
