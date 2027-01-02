# wait loops (no termination claim): mcf5225xEthInit mcf5225xEthEventHandler mcf5225xEthWritePhyReg mcf5225xEthReadPhyReg
@@ loop mcf5225xEthInit 1
loop variant 35 - i;
@@ loop mcf5225xEthInitBufferDesc 0
loop unroll MCF5225X_ETH_TX_BUFFER_COUNT;
loop variant MCF5225X_ETH_TX_BUFFER_COUNT - i;
@@ loop mcf5225xEthInitBufferDesc 1
loop unroll MCF5225X_ETH_RX_BUFFER_COUNT;
loop variant MCF5225X_ETH_RX_BUFFER_COUNT - i;
@@ loop mcf5225xEthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop mcf5225xEthCalcCrc 0
loop variant length - i;
@@ loop mcf5225xEthCalcCrc 1
loop variant 8 - j;
@@ contract mcf5225xEthInit
requires \valid(interface);
exits \false;
@@ contract mcf5225xEthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcf5225xEthInitBufferDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcf5225xEthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcf5225xEthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcf5225xEthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcf5225xEthEventHandler
requires \valid(interface);
exits \false;
@@ contract mcf5225xEthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract mcf5225xEthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcf5225xEthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcf5225xEthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcf5225xEthWritePhyReg
exits \false;
@@ contract mcf5225xEthReadPhyReg
exits \false;
@@ contract mcf5225xEthCalcCrc
requires \valid_read((uint8_t *)data+(0..length-1)) && \initialized((uint8_t *)data+(0..length-1));
terminates \true; exits \false;
