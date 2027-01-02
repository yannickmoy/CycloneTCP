# wait loops (no termination claim): mcxe24EthInit mcxe24EthEventHandler mcxe24EthWritePhyReg mcxe24EthReadPhyReg
@@ loop mcxe24EthInitBufferDesc 0
loop unroll MCXE24_ETH_TX_BUFFER_COUNT;
loop variant MCXE24_ETH_TX_BUFFER_COUNT - i;
@@ loop mcxe24EthInitBufferDesc 1
loop unroll MCXE24_ETH_RX_BUFFER_COUNT;
loop variant MCXE24_ETH_RX_BUFFER_COUNT - i;
@@ loop mcxe24EthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop mcxe24EthCalcCrc 0
loop variant length - i;
@@ loop mcxe24EthCalcCrc 1
loop variant 8 - j;
@@ contract mcxe24EthInit
requires \valid(interface);
exits \false;
@@ contract mcxe24EthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxe24EthInitBufferDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxe24EthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxe24EthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxe24EthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ENET_Transmit_IRQHandler
terminates \true; exits \false;
@@ contract ENET_Receive_IRQHandler
terminates \true; exits \false;
@@ contract ENET_Error_IRQHandler
terminates \true; exits \false;
@@ contract mcxe24EthEventHandler
requires \valid(interface);
exits \false;
@@ contract mcxe24EthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract mcxe24EthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxe24EthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxe24EthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxe24EthWritePhyReg
exits \false;
@@ contract mcxe24EthReadPhyReg
exits \false;
@@ contract mcxe24EthCalcCrc
requires \valid_read((uint8_t *)data+(0..length-1)) && \initialized((uint8_t *)data+(0..length-1));
terminates \true; exits \false;
