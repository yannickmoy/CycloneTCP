/* Generated. esp32EthDriver is driven through its NicDriver table, with a PHY, a switch or neither; between calls the DMA engine may
   change every descriptor word that does not hold an address. Received bytes are arbitrary. */
#include "@WORK@/ctx/driver_ctx.h"
#include "esp_intr_alloc.h"
#include "soc/dport_reg.h"
#include "soc/dport_access.h"
#include "soc/io_mux_reg.h"
#include "soc/gpio_sig_map.h"
#include "driver/gpio.h"
#include "rom/gpio.h"
#include "esp_private/periph_ctrl.h"
#include "core/net.h"
#include "drivers/mac/esp32_eth_driver.h"
/* Peripherals: one volatile object of the vendor's register type each, so a read may return any value. */

static volatile __typeof__(EMAC_DMABUSMODE_REG) proof_EMAC_DMABUSMODE_REG;
#undef EMAC_DMABUSMODE_REG
#define EMAC_DMABUSMODE_REG proof_EMAC_DMABUSMODE_REG
static volatile __typeof__(EMAC_MIIADDR_REG) proof_EMAC_MIIADDR_REG;
#undef EMAC_MIIADDR_REG
#define EMAC_MIIADDR_REG proof_EMAC_MIIADDR_REG
static volatile __typeof__(EMAC_CONFIG_REG) proof_EMAC_CONFIG_REG;
#undef EMAC_CONFIG_REG
#define EMAC_CONFIG_REG proof_EMAC_CONFIG_REG
static volatile __typeof__(EMAC_ADDR0HIGH_REG) proof_EMAC_ADDR0HIGH_REG;
#undef EMAC_ADDR0HIGH_REG
#define EMAC_ADDR0HIGH_REG proof_EMAC_ADDR0HIGH_REG
static volatile __typeof__(EMAC_ADDR0LOW_REG) proof_EMAC_ADDR0LOW_REG;
#undef EMAC_ADDR0LOW_REG
#define EMAC_ADDR0LOW_REG proof_EMAC_ADDR0LOW_REG
static volatile __typeof__(EMAC_ADDR1HIGH_REG) proof_EMAC_ADDR1HIGH_REG;
#undef EMAC_ADDR1HIGH_REG
#define EMAC_ADDR1HIGH_REG proof_EMAC_ADDR1HIGH_REG
static volatile __typeof__(EMAC_ADDR1LOW_REG) proof_EMAC_ADDR1LOW_REG;
#undef EMAC_ADDR1LOW_REG
#define EMAC_ADDR1LOW_REG proof_EMAC_ADDR1LOW_REG
static volatile __typeof__(EMAC_ADDR2HIGH_REG) proof_EMAC_ADDR2HIGH_REG;
#undef EMAC_ADDR2HIGH_REG
#define EMAC_ADDR2HIGH_REG proof_EMAC_ADDR2HIGH_REG
static volatile __typeof__(EMAC_ADDR2LOW_REG) proof_EMAC_ADDR2LOW_REG;
#undef EMAC_ADDR2LOW_REG
#define EMAC_ADDR2LOW_REG proof_EMAC_ADDR2LOW_REG
static volatile __typeof__(EMAC_ADDR3HIGH_REG) proof_EMAC_ADDR3HIGH_REG;
#undef EMAC_ADDR3HIGH_REG
#define EMAC_ADDR3HIGH_REG proof_EMAC_ADDR3HIGH_REG
static volatile __typeof__(EMAC_ADDR3LOW_REG) proof_EMAC_ADDR3LOW_REG;
#undef EMAC_ADDR3LOW_REG
#define EMAC_ADDR3LOW_REG proof_EMAC_ADDR3LOW_REG
static volatile __typeof__(EMAC_FF_REG) proof_EMAC_FF_REG;
#undef EMAC_FF_REG
#define EMAC_FF_REG proof_EMAC_FF_REG
static volatile __typeof__(EMAC_FC_REG) proof_EMAC_FC_REG;
#undef EMAC_FC_REG
#define EMAC_FC_REG proof_EMAC_FC_REG
static volatile __typeof__(EMAC_DMAOPERATION_MODE_REG) proof_EMAC_DMAOPERATION_MODE_REG;
#undef EMAC_DMAOPERATION_MODE_REG
#define EMAC_DMAOPERATION_MODE_REG proof_EMAC_DMAOPERATION_MODE_REG
static volatile __typeof__(EMAC_INTMASK_REG) proof_EMAC_INTMASK_REG;
#undef EMAC_INTMASK_REG
#define EMAC_INTMASK_REG proof_EMAC_INTMASK_REG
static volatile __typeof__(EMAC_DMAIN_EN_REG) proof_EMAC_DMAIN_EN_REG;
#undef EMAC_DMAIN_EN_REG
#define EMAC_DMAIN_EN_REG proof_EMAC_DMAIN_EN_REG
static volatile __typeof__(EMAC_EX_PHYINF_CONF_REG) proof_EMAC_EX_PHYINF_CONF_REG;
#undef EMAC_EX_PHYINF_CONF_REG
#define EMAC_EX_PHYINF_CONF_REG proof_EMAC_EX_PHYINF_CONF_REG
static volatile __typeof__(EMAC_EX_CLK_CTRL_REG) proof_EMAC_EX_CLK_CTRL_REG;
#undef EMAC_EX_CLK_CTRL_REG
#define EMAC_EX_CLK_CTRL_REG proof_EMAC_EX_CLK_CTRL_REG
static volatile __typeof__(EMAC_EX_OSCCLK_CONF_REG) proof_EMAC_EX_OSCCLK_CONF_REG;
#undef EMAC_EX_OSCCLK_CONF_REG
#define EMAC_EX_OSCCLK_CONF_REG proof_EMAC_EX_OSCCLK_CONF_REG
static volatile __typeof__(EMAC_DMATXBASEADDR_REG) proof_EMAC_DMATXBASEADDR_REG;
#undef EMAC_DMATXBASEADDR_REG
#define EMAC_DMATXBASEADDR_REG proof_EMAC_DMATXBASEADDR_REG
static volatile __typeof__(EMAC_DMARXBASEADDR_REG) proof_EMAC_DMARXBASEADDR_REG;
#undef EMAC_DMARXBASEADDR_REG
#define EMAC_DMARXBASEADDR_REG proof_EMAC_DMARXBASEADDR_REG
static volatile __typeof__(EMAC_DMASTATUS_REG) proof_EMAC_DMASTATUS_REG;
#undef EMAC_DMASTATUS_REG
#define EMAC_DMASTATUS_REG proof_EMAC_DMASTATUS_REG
static volatile __typeof__(EMAC_DMATXPOLLDEMAND_REG) proof_EMAC_DMATXPOLLDEMAND_REG;
#undef EMAC_DMATXPOLLDEMAND_REG
#define EMAC_DMATXPOLLDEMAND_REG proof_EMAC_DMATXPOLLDEMAND_REG
static volatile __typeof__(EMAC_DMARXPOLLDEMAND_REG) proof_EMAC_DMARXPOLLDEMAND_REG;
#undef EMAC_DMARXPOLLDEMAND_REG
#define EMAC_DMARXPOLLDEMAND_REG proof_EMAC_DMARXPOLLDEMAND_REG
static volatile __typeof__(EMAC_MIIDATA_REG) proof_EMAC_MIIDATA_REG;
#undef EMAC_MIIDATA_REG
#define EMAC_MIIDATA_REG proof_EMAC_MIIDATA_REG
#include "drivers/mac/esp32_eth_driver.c"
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
   esp32EthIrqHandler(&nif); dma();
}

#define DRV esp32EthDriver
#include "@WORK@/ctx/driver_main.h"
