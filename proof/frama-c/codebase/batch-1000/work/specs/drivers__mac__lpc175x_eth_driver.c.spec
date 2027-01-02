# wait loops (no termination claim): lpc175xEthEventHandler
@@ loop lpc175xEthInitDesc 0
loop unroll LPC175X_ETH_TX_BUFFER_COUNT;
loop variant LPC175X_ETH_TX_BUFFER_COUNT - i;
@@ loop lpc175xEthInitDesc 1
loop unroll LPC175X_ETH_RX_BUFFER_COUNT;
loop variant LPC175X_ETH_RX_BUFFER_COUNT - i;
@@ loop lpc175xEthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop lpc175xEthWriteSmi 0
loop variant length;
@@ loop lpc175xEthReadSmi 0
loop variant length;
@@ loop lpc175xEthCalcCrc 0
loop variant length - i;
@@ loop lpc175xEthCalcCrc 1
loop variant 8 - j;
@@ contract lpc175xEthInit
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc175xEthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc175xEthInitDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc175xEthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc175xEthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc175xEthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ENET_IRQHandler
terminates \true; exits \false;
@@ contract lpc175xEthEventHandler
requires \valid(interface);
exits \false;
@@ contract lpc175xEthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract lpc175xEthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc175xEthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc175xEthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc175xEthWritePhyReg
terminates \true; exits \false;
@@ contract lpc175xEthReadPhyReg
terminates \true; exits \false;
@@ contract lpc175xEthWriteSmi
terminates \true; exits \false;
@@ contract lpc175xEthReadSmi
terminates \true; exits \false;
@@ contract lpc175xEthCalcCrc
requires \valid_read((uint8_t *)data+(0..length-1)) && \initialized((uint8_t *)data+(0..length-1));
terminates \true; exits \false;
@@ before lpc175xEthSendPacket "if(j == LPC_EMAC->TxConsumeIndex)"
admit hardware_index: i < LPC175X_ETH_TX_BUFFER_COUNT;
@@ before lpc175xEthSendPacket "LPC_EMAC->TxProduceIndex = i;"
assert written_index: i < LPC175X_ETH_TX_BUFFER_COUNT;
@@ before lpc175xEthReceivePacket "if(i != LPC_EMAC->RxProduceIndex)"
admit hardware_index: i < LPC175X_ETH_RX_BUFFER_COUNT;
@@ before lpc175xEthReceivePacket "LPC_EMAC->RxConsumeIndex = i;"
assert written_index: i < LPC175X_ETH_RX_BUFFER_COUNT;
