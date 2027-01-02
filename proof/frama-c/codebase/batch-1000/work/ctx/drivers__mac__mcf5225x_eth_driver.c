/* Generated. mcf5225xEthDriver is driven through its NicDriver table, with a PHY, a switch or neither; between calls the DMA engine may
   change every descriptor word that does not hold an address. Received bytes are arbitrary. */
#include "@WORK@/ctx/driver_ctx.h"
#include "mcf52259.h"
#include "core/net.h"
#include "drivers/mac/mcf5225x_eth_driver.h"
/* Peripherals: one volatile object of the vendor's register type each, so a read may return any value. */

static volatile __typeof__(MCF_FEC_ECR) proof_MCF_FEC_ECR;
#undef MCF_FEC_ECR
#define MCF_FEC_ECR proof_MCF_FEC_ECR
static volatile __typeof__(MCF_FEC_RCR) proof_MCF_FEC_RCR;
#undef MCF_FEC_RCR
#define MCF_FEC_RCR proof_MCF_FEC_RCR
static volatile __typeof__(MCF_FEC_TCR) proof_MCF_FEC_TCR;
#undef MCF_FEC_TCR
#define MCF_FEC_TCR proof_MCF_FEC_TCR
static volatile __typeof__(MCF_FEC_MSCR) proof_MCF_FEC_MSCR;
#undef MCF_FEC_MSCR
#define MCF_FEC_MSCR proof_MCF_FEC_MSCR
static volatile __typeof__(MCF_FEC_PAUR) proof_MCF_FEC_PAUR;
#undef MCF_FEC_PAUR
#define MCF_FEC_PAUR proof_MCF_FEC_PAUR
static volatile __typeof__(MCF_FEC_PALR) proof_MCF_FEC_PALR;
#undef MCF_FEC_PALR
#define MCF_FEC_PALR proof_MCF_FEC_PALR
static volatile __typeof__(MCF_FEC_IALR) proof_MCF_FEC_IALR;
#undef MCF_FEC_IALR
#define MCF_FEC_IALR proof_MCF_FEC_IALR
static volatile __typeof__(MCF_FEC_IAUR) proof_MCF_FEC_IAUR;
#undef MCF_FEC_IAUR
#define MCF_FEC_IAUR proof_MCF_FEC_IAUR
static volatile __typeof__(MCF_FEC_GALR) proof_MCF_FEC_GALR;
#undef MCF_FEC_GALR
#define MCF_FEC_GALR proof_MCF_FEC_GALR
static volatile __typeof__(MCF_FEC_GAUR) proof_MCF_FEC_GAUR;
#undef MCF_FEC_GAUR
#define MCF_FEC_GAUR proof_MCF_FEC_GAUR
static volatile __typeof__(MCF_FEC_EIR) proof_MCF_FEC_EIR;
#undef MCF_FEC_EIR
#define MCF_FEC_EIR proof_MCF_FEC_EIR
static volatile __typeof__(MCF_FEC_EIMR) proof_MCF_FEC_EIMR;
#undef MCF_FEC_EIMR
#define MCF_FEC_EIMR proof_MCF_FEC_EIMR
static volatile __typeof__(MCF_FEC_RDAR) proof_MCF_FEC_RDAR;
#undef MCF_FEC_RDAR
#define MCF_FEC_RDAR proof_MCF_FEC_RDAR
static volatile __typeof__(MCF_GPIO_PTIPAR) proof_MCF_GPIO_PTIPAR;
#undef MCF_GPIO_PTIPAR
#define MCF_GPIO_PTIPAR proof_MCF_GPIO_PTIPAR
static volatile __typeof__(MCF_GPIO_PTJPAR) proof_MCF_GPIO_PTJPAR;
#undef MCF_GPIO_PTJPAR
#define MCF_GPIO_PTJPAR proof_MCF_GPIO_PTJPAR
static volatile __typeof__(MCF_GPIO_PNQPAR) proof_MCF_GPIO_PNQPAR;
#undef MCF_GPIO_PNQPAR
#define MCF_GPIO_PNQPAR proof_MCF_GPIO_PNQPAR
static volatile __typeof__(MCF_RCM_RCR) proof_MCF_RCM_RCR;
#undef MCF_RCM_RCR
#define MCF_RCM_RCR proof_MCF_RCM_RCR
static volatile __typeof__(MCF_FEC_ETSDR) proof_MCF_FEC_ETSDR;
#undef MCF_FEC_ETSDR
#define MCF_FEC_ETSDR proof_MCF_FEC_ETSDR
static volatile __typeof__(MCF_FEC_ERDSR) proof_MCF_FEC_ERDSR;
#undef MCF_FEC_ERDSR
#define MCF_FEC_ERDSR proof_MCF_FEC_ERDSR
static volatile __typeof__(MCF_FEC_EMRBR) proof_MCF_FEC_EMRBR;
#undef MCF_FEC_EMRBR
#define MCF_FEC_EMRBR proof_MCF_FEC_EMRBR
static volatile __typeof__(MCF_INTC0_IMRL) proof_MCF_INTC0_IMRL;
#undef MCF_INTC0_IMRL
#define MCF_INTC0_IMRL proof_MCF_INTC0_IMRL
static volatile __typeof__(MCF_INTC0_IMRH) proof_MCF_INTC0_IMRH;
#undef MCF_INTC0_IMRH
#define MCF_INTC0_IMRH proof_MCF_INTC0_IMRH
static volatile __typeof__(MCF_FEC_TDAR) proof_MCF_FEC_TDAR;
#undef MCF_FEC_TDAR
#define MCF_FEC_TDAR proof_MCF_FEC_TDAR
static volatile __typeof__(MCF_FEC_MMFR) proof_MCF_FEC_MMFR;
#undef MCF_FEC_MMFR
#define MCF_FEC_MMFR proof_MCF_FEC_MMFR
#include "@WORK@/ctx/extra/mcf5225x_eth_driver.h"
#include "drivers/mac/mcf5225x_eth_driver.c"
static void dma(void)
{
   int k;
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txBufferDesc) / sizeof(txBufferDesc[0])); k++) txBufferDesc[k].status = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(txBufferDesc) / sizeof(txBufferDesc[0])); k++) txBufferDesc[k].length = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxBufferDesc) / sizeof(rxBufferDesc[0])); k++) rxBufferDesc[k].status = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   //@ loop unroll 64;
   for(k = 0; k < (int) (sizeof(rxBufferDesc) / sizeof(rxBufferDesc[0])); k++) rxBufferDesc[k].length = Frama_C_unsigned_int_interval(0, 0xFFFFFFFF);
   Frama_C_make_unknown((char *) rxBuffer, sizeof(rxBuffer));
}
static NetInterface nif;
static void irqs(void)
{
   ;
}

#define DRV mcf5225xEthDriver
#include "@WORK@/ctx/driver_main.h"
