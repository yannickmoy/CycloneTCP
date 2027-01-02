# wait loops (no termination claim): lpc176xEthEventHandler lpc176xEthWritePhyReg lpc176xEthReadPhyReg
@@ loop lpc176xEthInitDesc 0
loop unroll LPC176X_ETH_TX_BUFFER_COUNT;
loop variant LPC176X_ETH_TX_BUFFER_COUNT - i;
@@ loop lpc176xEthInitDesc 1
loop unroll LPC176X_ETH_RX_BUFFER_COUNT;
loop variant LPC176X_ETH_RX_BUFFER_COUNT - i;
@@ loop lpc176xEthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop lpc176xEthCalcCrc 0
loop variant length - i;
@@ loop lpc176xEthCalcCrc 1
loop variant 8 - j;
@@ contract lpc176xEthInit
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc176xEthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc176xEthInitDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc176xEthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc176xEthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc176xEthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ENET_IRQHandler
terminates \true; exits \false;
@@ contract lpc176xEthEventHandler
requires \valid(interface);
exits \false;
@@ contract lpc176xEthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract lpc176xEthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc176xEthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc176xEthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc176xEthWritePhyReg
exits \false;
@@ contract lpc176xEthReadPhyReg
exits \false;
@@ contract lpc176xEthCalcCrc
requires \valid_read((uint8_t *)data+(0..length-1)) && \initialized((uint8_t *)data+(0..length-1));
terminates \true; exits \false;
@@ before lpc176xEthSendPacket "if(j == LPC_EMAC->TxConsumeIndex)"
admit hardware_index: i < LPC176X_ETH_TX_BUFFER_COUNT;
@@ before lpc176xEthSendPacket "LPC_EMAC->TxProduceIndex = i;"
assert written_index: i < LPC176X_ETH_TX_BUFFER_COUNT;
@@ before lpc176xEthReceivePacket "if(i != LPC_EMAC->RxProduceIndex)"
admit hardware_index: i < LPC176X_ETH_RX_BUFFER_COUNT;
@@ before lpc176xEthReceivePacket "LPC_EMAC->RxConsumeIndex = i;"
assert written_index: i < LPC176X_ETH_RX_BUFFER_COUNT;
