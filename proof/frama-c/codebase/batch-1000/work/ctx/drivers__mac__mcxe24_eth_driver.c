/* Generated. mcxe24EthDriver is driven through its NicDriver table, with a PHY, a switch or neither; between calls the DMA engine may
   change every descriptor word that does not hold an address. Received bytes are arbitrary. */
#include "@WORK@/ctx/driver_ctx.h"
#include "fsl_device_registers.h"
#include "fsl_clock.h"
#include "core/net.h"
#include "drivers/mac/mcxe24_eth_driver.h"
/* Peripherals: one volatile object of the vendor's register type each, so a read may return any value. */
#ifdef ENET
static volatile __typeof__(*ENET) proof_ENET;
#undef ENET
#define ENET (&proof_ENET)
#endif
#ifdef GPIOC
static volatile __typeof__(*GPIOC) proof_GPIOC;
#undef GPIOC
#define GPIOC (&proof_GPIOC)
#endif
#ifdef PORTB
static volatile __typeof__(*PORTB) proof_PORTB;
#undef PORTB
#define PORTB (&proof_PORTB)
#endif
#ifdef PORTC
static volatile __typeof__(*PORTC) proof_PORTC;
#undef PORTC
#define PORTC (&proof_PORTC)
#endif
#ifdef PORTD
static volatile __typeof__(*PORTD) proof_PORTD;
#undef PORTD
#define PORTD (&proof_PORTD)
#endif
#ifdef PORTE
static volatile __typeof__(*PORTE) proof_PORTE;
#undef PORTE
#define PORTE (&proof_PORTE)
#endif
#ifdef SIM
static volatile __typeof__(*SIM) proof_SIM;
#undef SIM
#define SIM (&proof_SIM)
#endif
#ifdef SYSMPU
static volatile __typeof__(*SYSMPU) proof_SYSMPU;
#undef SYSMPU
#define SYSMPU (&proof_SYSMPU)
#endif

#include "drivers/mac/mcxe24_eth_driver.c"
static void dma(void)
{
   int k;
   Frama_C_make_unknown((char *) txBufferDesc, sizeof(txBufferDesc));
   Frama_C_make_unknown((char *) rxBufferDesc, sizeof(rxBufferDesc));
   Frama_C_make_unknown((char *) rxBuffer, sizeof(rxBuffer));
}
static NetInterface nif;
static void irqs(void)
{
   ENET_Transmit_IRQHandler(); dma();
   ENET_Receive_IRQHandler(); dma();
   ENET_Error_IRQHandler(); dma();
}

#define DRV mcxe24EthDriver
#include "@WORK@/ctx/driver_main.h"
