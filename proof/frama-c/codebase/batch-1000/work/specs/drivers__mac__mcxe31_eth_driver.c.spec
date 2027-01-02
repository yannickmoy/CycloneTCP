# wait loops (no termination claim): mcxe31EthInit mcxe31EthEventHandler mcxe31EthWritePhyReg mcxe31EthReadPhyReg
@@ loop mcxe31EthInitDmaDesc 0
loop unroll MCXE31_ETH_TX_BUFFER_COUNT;
loop variant MCXE31_ETH_TX_BUFFER_COUNT - i;
@@ loop mcxe31EthInitDmaDesc 1
loop unroll MCXE31_ETH_RX_BUFFER_COUNT;
loop variant MCXE31_ETH_RX_BUFFER_COUNT - i;
@@ loop mcxe31EthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop mcxe31EthCalcCrc 0
loop variant length - i;
@@ loop mcxe31EthCalcCrc 1
loop variant 8 - j;
@@ contract mcxe31EthInit
requires \valid(interface);
exits \false;
@@ contract mcxe31EthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxe31EthInitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxe31EthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxe31EthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxe31EthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract EMAC_0_IRQHandler
terminates \true; exits \false;
@@ contract mcxe31EthEventHandler
requires \valid(interface);
exits \false;
@@ contract mcxe31EthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract mcxe31EthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxe31EthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxe31EthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxe31EthWritePhyReg
exits \false;
@@ contract mcxe31EthReadPhyReg
exits \false;
@@ contract mcxe31EthCalcCrc
requires \valid_read((uint8_t *)data+(0..length-1)) && \initialized((uint8_t *)data+(0..length-1));
terminates \true; exits \false;
