# wait loops (no termination claim): lpc23xxEthEventHandler lpc23xxEthWritePhyReg lpc23xxEthReadPhyReg
@@ loop lpc23xxEthInitDesc 0
loop unroll LPC23XX_ETH_TX_BUFFER_COUNT;
loop variant LPC23XX_ETH_TX_BUFFER_COUNT - i;
@@ loop lpc23xxEthInitDesc 1
loop unroll LPC23XX_ETH_RX_BUFFER_COUNT;
loop variant LPC23XX_ETH_RX_BUFFER_COUNT - i;
@@ loop lpc23xxEthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop lpc23xxEthCalcCrc 0
loop variant length - i;
@@ loop lpc23xxEthCalcCrc 1
loop variant 8 - j;
@@ contract lpc23xxEthInit
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc23xxEthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc23xxEthInitDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc23xxEthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc23xxEthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc23xxEthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc23xxEthIrqHandler
terminates \true; exits \false;
@@ contract lpc23xxEthEventHandler
requires \valid(interface);
exits \false;
@@ contract lpc23xxEthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract lpc23xxEthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc23xxEthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc23xxEthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc23xxEthWritePhyReg
exits \false;
@@ contract lpc23xxEthReadPhyReg
exits \false;
@@ contract lpc23xxEthCalcCrc
requires \valid_read((uint8_t *)data+(0..length-1)) && \initialized((uint8_t *)data+(0..length-1));
terminates \true; exits \false;
