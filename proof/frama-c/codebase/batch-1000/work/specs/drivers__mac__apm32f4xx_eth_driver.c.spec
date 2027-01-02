# wait loops (no termination claim): apm32f4xxEthInit apm32f4xxEthEventHandler apm32f4xxEthWritePhyReg apm32f4xxEthReadPhyReg
@@ loop apm32f4xxEthInitDmaDesc 0
loop unroll APM32F4XX_ETH_TX_BUFFER_COUNT;
loop variant APM32F4XX_ETH_TX_BUFFER_COUNT - i;
@@ loop apm32f4xxEthInitDmaDesc 1
loop unroll APM32F4XX_ETH_RX_BUFFER_COUNT;
loop variant APM32F4XX_ETH_RX_BUFFER_COUNT - i;
@@ loop apm32f4xxEthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop apm32f4xxEthCalcCrc 0
loop variant length - i;
@@ loop apm32f4xxEthCalcCrc 1
loop variant 8 - j;
@@ contract apm32f4xxEthInit
requires \valid(interface);
exits \false;
@@ contract apm32f4xxEthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract apm32f4xxEthInitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract apm32f4xxEthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract apm32f4xxEthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract apm32f4xxEthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ETH_IRQHandler
terminates \true; exits \false;
@@ contract apm32f4xxEthEventHandler
requires \valid(interface);
exits \false;
@@ contract apm32f4xxEthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract apm32f4xxEthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract apm32f4xxEthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract apm32f4xxEthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract apm32f4xxEthWritePhyReg
exits \false;
@@ contract apm32f4xxEthReadPhyReg
exits \false;
@@ contract apm32f4xxEthCalcCrc
requires \valid_read((uint8_t *)data+(0..length-1)) && \initialized((uint8_t *)data+(0..length-1));
terminates \true; exits \false;
