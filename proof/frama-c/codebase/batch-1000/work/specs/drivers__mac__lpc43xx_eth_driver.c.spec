# wait loops (no termination claim): lpc43xxEthInit lpc43xxEthInitGpio lpc43xxEthEventHandler lpc43xxEthWritePhyReg lpc43xxEthReadPhyReg
@@ loop lpc43xxEthInitDmaDesc 0
loop unroll LPC43XX_ETH_TX_BUFFER_COUNT;
loop variant LPC43XX_ETH_TX_BUFFER_COUNT - i;
@@ loop lpc43xxEthInitDmaDesc 1
loop unroll LPC43XX_ETH_RX_BUFFER_COUNT;
loop variant LPC43XX_ETH_RX_BUFFER_COUNT - i;
@@ loop lpc43xxEthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop lpc43xxEthCalcCrc 0
loop variant length - i;
@@ loop lpc43xxEthCalcCrc 1
loop variant 8 - j;
@@ contract lpc43xxEthInit
requires \valid(interface);
exits \false;
@@ contract lpc43xxEthInitGpio
requires \valid(interface);
exits \false;
@@ contract lpc43xxEthInitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc43xxEthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc43xxEthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc43xxEthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ETHERNET_IRQHandler
terminates \true; exits \false;
@@ contract lpc43xxEthEventHandler
requires \valid(interface);
exits \false;
@@ contract lpc43xxEthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract lpc43xxEthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc43xxEthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc43xxEthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc43xxEthWritePhyReg
exits \false;
@@ contract lpc43xxEthReadPhyReg
exits \false;
@@ contract lpc43xxEthCalcCrc
requires \valid_read((uint8_t *)data+(0..length-1)) && \initialized((uint8_t *)data+(0..length-1));
terminates \true; exits \false;
