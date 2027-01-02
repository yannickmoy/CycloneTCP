# wait loops (no termination claim): rm57EthInit rm57EthEventHandler rm57EthWritePhyReg rm57EthReadPhyReg
@@ loop rm57EthInit 2
loop variant EMAC_CH7 - channel;
@@ loop rm57EthInit 3
loop variant EMAC_CH7 - channel;
@@ loop rm57EthInitBufferDesc 0
loop unroll RM57_ETH_TX_BUFFER_COUNT;
loop variant RM57_ETH_TX_BUFFER_COUNT - i;
@@ loop rm57EthInitBufferDesc 1
loop unroll RM57_ETH_RX_BUFFER_COUNT;
loop variant RM57_ETH_RX_BUFFER_COUNT - i;
@@ loop rm57EthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ contract rm57EthInit
requires \valid(interface);
exits \false;
@@ contract rm57EthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract rm57EthInitBufferDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract rm57EthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract rm57EthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract rm57EthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract rm57EthTxIrqHandler
terminates \true; exits \false;
@@ contract rm57EthRxIrqHandler
terminates \true; exits \false;
@@ contract rm57EthEventHandler
requires \valid(interface);
exits \false;
@@ contract rm57EthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract rm57EthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract rm57EthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract rm57EthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract rm57EthWritePhyReg
exits \false;
@@ contract rm57EthReadPhyReg
exits \false;
