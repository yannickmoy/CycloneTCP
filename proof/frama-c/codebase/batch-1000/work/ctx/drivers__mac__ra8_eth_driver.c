/* Generated. ra8EthDriver is driven through its NicDriver table, with a PHY, a switch or neither; between calls the DMA engine may
   change every descriptor word that does not hold an address. Received bytes are arbitrary. */
#include "@WORK@/ctx/driver_ctx.h"
#include "bsp_api.h"
#include "core/net.h"
#include "drivers/mac/ra8_eth_driver.h"
/* Peripherals: one volatile object of the vendor's register type each, so a read may return any value. */
#ifdef R_ETHERC0
static volatile __typeof__(*R_ETHERC0) proof_R_ETHERC0;
#undef R_ETHERC0
#define R_ETHERC0 (&proof_R_ETHERC0)
#endif
#ifdef R_ETHERC_EDMAC
static volatile __typeof__(*R_ETHERC_EDMAC) proof_R_ETHERC_EDMAC;
#undef R_ETHERC_EDMAC
#define R_ETHERC_EDMAC (&proof_R_ETHERC_EDMAC)
#endif
#ifdef R_ICU
static volatile __typeof__(*R_ICU) proof_R_ICU;
#undef R_ICU
#define R_ICU (&proof_R_ICU)
#endif
#ifdef R_MSTP
static volatile __typeof__(*R_MSTP) proof_R_MSTP;
#undef R_MSTP
#define R_MSTP (&proof_R_MSTP)
#endif
#ifdef R_PFS
static volatile __typeof__(*R_PFS) proof_R_PFS;
#undef R_PFS
#define R_PFS (&proof_R_PFS)
#endif
#ifdef R_PMISC
static volatile __typeof__(*R_PMISC) proof_R_PMISC;
#undef R_PMISC
#define R_PMISC (&proof_R_PMISC)
#endif
#ifdef R_PORT4
static volatile __typeof__(*R_PORT4) proof_R_PORT4;
#undef R_PORT4
#define R_PORT4 (&proof_R_PORT4)
#endif
#ifdef R_PORT7
static volatile __typeof__(*R_PORT7) proof_R_PORT7;
#undef R_PORT7
#define R_PORT7 (&proof_R_PORT7)
#endif
#ifdef R_PORTB
static volatile __typeof__(*R_PORTB) proof_R_PORTB;
#undef R_PORTB
#define R_PORTB (&proof_R_PORTB)
#endif
#ifdef R_SYSTEM
static volatile __typeof__(*R_SYSTEM) proof_R_SYSTEM;
#undef R_SYSTEM
#define R_SYSTEM (&proof_R_SYSTEM)
#endif

#include "drivers/mac/ra8_eth_driver.c"
static void dma(void)
{
   int k;
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txDmaDesc) / sizeof(txDmaDesc[0])); k++) txDmaDesc[k].td0 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txDmaDesc) / sizeof(txDmaDesc[0])); k++) txDmaDesc[k].td1 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txDmaDesc) / sizeof(txDmaDesc[0])); k++) txDmaDesc[k].padding = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxDmaDesc) / sizeof(rxDmaDesc[0])); k++) rxDmaDesc[k].rd0 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxDmaDesc) / sizeof(rxDmaDesc[0])); k++) rxDmaDesc[k].rd1 = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxDmaDesc) / sizeof(rxDmaDesc[0])); k++) rxDmaDesc[k].padding = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   Frama_C_make_unknown((char *) rxBuffer, sizeof(rxBuffer));
}
static NetInterface nif;
static void irqs(void)
{
   EDMAC0_EINT_IRQHandler(); dma();
}

#define DRV ra8EthDriver
#include "@WORK@/ctx/driver_main.h"
