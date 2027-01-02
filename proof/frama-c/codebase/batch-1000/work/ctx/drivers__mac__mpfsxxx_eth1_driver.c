// RANGE: 0x0C000000-0xFFFFFFFF
// EVAX: -eva-ilevel 128 -eva-split-limit 200 -eva-domains octagon
/* Generated. mpfsxxxEth1Driver is driven through its NicDriver table, with a PHY, a switch or neither; between calls the DMA engine may
   change every descriptor word that does not hold an address. Received bytes are arbitrary. */
#include "@WORK@/ctx/driver_ctx.h"
#include <limits.h>
#include "mpfs_hal/common/mss_plic.h"
#include "mpfs_hal/common/mss_sysreg.h"
#include "drivers/mss/mss_ethernet_mac/mss_ethernet_registers.h"
#include "drivers/mss/mss_ethernet_mac/mss_ethernet_mac_regs.h"
#include "core/net.h"
#include "drivers/mac/mpfsxxx_eth1_driver.h"
#if defined(USE_MPFS_ICICLE_KIT_ES)
#endif
/* Peripherals: one volatile object of the vendor's register type each, so a read may return any value. */
#ifdef MAC0
static volatile __typeof__(*MAC0) proof_MAC0;
#undef MAC0
#define MAC0 (&proof_MAC0)
#endif
#ifdef MAC1
static volatile __typeof__(*MAC1) proof_MAC1;
#undef MAC1
#define MAC1 (&proof_MAC1)
#endif
#ifdef SYSREG
static volatile __typeof__(*SYSREG) proof_SYSREG;
#undef SYSREG
#define SYSREG (&proof_SYSREG)
#endif

#include "drivers/mac/mpfsxxx_eth1_driver.c"
static void dma(void)
{
   int k;
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txBufferDesc) / sizeof(txBufferDesc[0])); k++) txBufferDesc[k].status = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txBufferDesc) / sizeof(txBufferDesc[0])); k++) txBufferDesc[k].reserved = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txBufferDesc) / sizeof(txBufferDesc[0])); k++) txBufferDesc[k].nanoSeconds = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txBufferDesc) / sizeof(txBufferDesc[0])); k++) txBufferDesc[k].seconds = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxBufferDesc) / sizeof(rxBufferDesc[0])); k++) rxBufferDesc[k].status = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxBufferDesc) / sizeof(rxBufferDesc[0])); k++) rxBufferDesc[k].reserved = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxBufferDesc) / sizeof(rxBufferDesc[0])); k++) rxBufferDesc[k].nanoSeconds = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxBufferDesc) / sizeof(rxBufferDesc[0])); k++) rxBufferDesc[k].seconds = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(dummyTxBufferDesc) / sizeof(dummyTxBufferDesc[0])); k++) dummyTxBufferDesc[k].status = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(dummyTxBufferDesc) / sizeof(dummyTxBufferDesc[0])); k++) dummyTxBufferDesc[k].reserved = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(dummyTxBufferDesc) / sizeof(dummyTxBufferDesc[0])); k++) dummyTxBufferDesc[k].nanoSeconds = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(dummyTxBufferDesc) / sizeof(dummyTxBufferDesc[0])); k++) dummyTxBufferDesc[k].seconds = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(dummyRxBufferDesc) / sizeof(dummyRxBufferDesc[0])); k++) dummyRxBufferDesc[k].addrLow = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(dummyRxBufferDesc) / sizeof(dummyRxBufferDesc[0])); k++) dummyRxBufferDesc[k].status = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(dummyRxBufferDesc) / sizeof(dummyRxBufferDesc[0])); k++) dummyRxBufferDesc[k].reserved = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(dummyRxBufferDesc) / sizeof(dummyRxBufferDesc[0])); k++) dummyRxBufferDesc[k].nanoSeconds = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(dummyRxBufferDesc) / sizeof(dummyRxBufferDesc[0])); k++) dummyRxBufferDesc[k].seconds = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   Frama_C_make_unknown((char *) rxBuffer, sizeof(rxBuffer)); Frama_C_make_unknown((char *) dummyRxBuffer, sizeof(dummyRxBuffer));
}
static NetInterface nif;
static void irqs(void)
{
   mac0_int_plic_IRQHandler(); dma();
}
#define RX_ONCE 1
#define DRV mpfsxxxEth1Driver
#include "@WORK@/ctx/driver_main.h"
