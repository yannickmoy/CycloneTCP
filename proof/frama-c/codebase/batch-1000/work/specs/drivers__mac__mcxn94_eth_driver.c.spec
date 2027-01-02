# wait loops (no termination claim): mcxn94EthInit mcxn94EthEventHandler mcxn94EthWritePhyReg mcxn94EthReadPhyReg
@@ loop mcxn94EthInitDmaDesc 0
loop unroll MCXN94_ETH_TX_BUFFER_COUNT;
loop variant MCXN94_ETH_TX_BUFFER_COUNT - i;
@@ loop mcxn94EthInitDmaDesc 1
loop unroll MCXN94_ETH_RX_BUFFER_COUNT;
loop variant MCXN94_ETH_RX_BUFFER_COUNT - i;
@@ loop mcxn94EthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ contract mcxn94EthInit
requires \valid(interface);
exits \false;
@@ contract mcxn94EthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxn94EthInitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxn94EthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxn94EthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxn94EthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ETHERNET_IRQHandler
terminates \true; exits \false;
@@ contract mcxn94EthEventHandler
requires \valid(interface);
exits \false;
@@ contract mcxn94EthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract mcxn94EthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxn94EthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxn94EthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxn94EthWritePhyReg
exits \false;
@@ contract mcxn94EthReadPhyReg
exits \false;
