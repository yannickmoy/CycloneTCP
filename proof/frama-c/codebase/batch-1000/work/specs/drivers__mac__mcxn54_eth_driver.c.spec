# wait loops (no termination claim): mcxn54EthInit mcxn54EthEventHandler mcxn54EthWritePhyReg mcxn54EthReadPhyReg
@@ loop mcxn54EthInitDmaDesc 0
loop unroll MCXN54_ETH_TX_BUFFER_COUNT;
loop variant MCXN54_ETH_TX_BUFFER_COUNT - i;
@@ loop mcxn54EthInitDmaDesc 1
loop unroll MCXN54_ETH_RX_BUFFER_COUNT;
loop variant MCXN54_ETH_RX_BUFFER_COUNT - i;
@@ loop mcxn54EthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ contract mcxn54EthInit
requires \valid(interface);
exits \false;
@@ contract mcxn54EthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxn54EthInitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxn54EthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxn54EthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxn54EthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ETHERNET_IRQHandler
terminates \true; exits \false;
@@ contract mcxn54EthEventHandler
requires \valid(interface);
exits \false;
@@ contract mcxn54EthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract mcxn54EthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxn54EthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxn54EthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract mcxn54EthWritePhyReg
exits \false;
@@ contract mcxn54EthReadPhyReg
exits \false;
