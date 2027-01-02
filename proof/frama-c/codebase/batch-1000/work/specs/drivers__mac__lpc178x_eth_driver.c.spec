# wait loops (no termination claim): lpc178xEthEventHandler lpc178xEthWritePhyReg lpc178xEthReadPhyReg
@@ loop lpc178xEthInitDesc 0
loop unroll LPC178X_ETH_TX_BUFFER_COUNT;
loop variant LPC178X_ETH_TX_BUFFER_COUNT - i;
@@ loop lpc178xEthInitDesc 1
loop unroll LPC178X_ETH_RX_BUFFER_COUNT;
loop variant LPC178X_ETH_RX_BUFFER_COUNT - i;
@@ loop lpc178xEthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop lpc178xEthCalcCrc 0
loop variant length - i;
@@ loop lpc178xEthCalcCrc 1
loop variant 8 - j;
@@ contract lpc178xEthInit
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc178xEthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc178xEthInitDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc178xEthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc178xEthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc178xEthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ENET_IRQHandler
terminates \true; exits \false;
@@ contract lpc178xEthEventHandler
requires \valid(interface);
exits \false;
@@ contract lpc178xEthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract lpc178xEthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc178xEthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc178xEthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc178xEthWritePhyReg
exits \false;
@@ contract lpc178xEthReadPhyReg
exits \false;
@@ contract lpc178xEthCalcCrc
requires \valid_read((uint8_t *)data+(0..length-1)) && \initialized((uint8_t *)data+(0..length-1));
terminates \true; exits \false;
@@ before lpc178xEthSendPacket "if(j == LPC_EMAC->TxConsumeIndex)"
admit hardware_index: i < LPC178X_ETH_TX_BUFFER_COUNT;
@@ before lpc178xEthSendPacket "LPC_EMAC->TxProduceIndex = i;"
assert written_index: i < LPC178X_ETH_TX_BUFFER_COUNT;
@@ before lpc178xEthReceivePacket "if(i != LPC_EMAC->RxProduceIndex)"
admit hardware_index: i < LPC178X_ETH_RX_BUFFER_COUNT;
@@ before lpc178xEthReceivePacket "LPC_EMAC->RxConsumeIndex = i;"
assert written_index: i < LPC178X_ETH_RX_BUFFER_COUNT;
