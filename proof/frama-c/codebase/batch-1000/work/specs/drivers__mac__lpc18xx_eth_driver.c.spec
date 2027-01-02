# wait loops (no termination claim): lpc18xxEthInit lpc18xxEthInitGpio lpc18xxEthEventHandler lpc18xxEthWritePhyReg lpc18xxEthReadPhyReg
@@ loop lpc18xxEthInitDmaDesc 0
loop unroll LPC18XX_ETH_TX_BUFFER_COUNT;
loop variant LPC18XX_ETH_TX_BUFFER_COUNT - i;
@@ loop lpc18xxEthInitDmaDesc 1
loop unroll LPC18XX_ETH_RX_BUFFER_COUNT;
loop variant LPC18XX_ETH_RX_BUFFER_COUNT - i;
@@ loop lpc18xxEthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop lpc18xxEthCalcCrc 0
loop variant length - i;
@@ loop lpc18xxEthCalcCrc 1
loop variant 8 - j;
@@ contract lpc18xxEthInit
requires \valid(interface);
exits \false;
@@ contract lpc18xxEthInitGpio
requires \valid(interface);
exits \false;
@@ contract lpc18xxEthInitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc18xxEthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc18xxEthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc18xxEthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ETHERNET_IRQHandler
terminates \true; exits \false;
@@ contract lpc18xxEthEventHandler
requires \valid(interface);
exits \false;
@@ contract lpc18xxEthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract lpc18xxEthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc18xxEthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc18xxEthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc18xxEthWritePhyReg
exits \false;
@@ contract lpc18xxEthReadPhyReg
exits \false;
@@ contract lpc18xxEthCalcCrc
requires \valid_read((uint8_t *)data+(0..length-1)) && \initialized((uint8_t *)data+(0..length-1));
terminates \true; exits \false;
