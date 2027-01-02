# wait loops (no termination claim): m5531EthInit m5531EthEventHandler m5531EthWritePhyReg m5531EthReadPhyReg
@@ loop m5531EthInitDmaDesc 0
loop unroll M5531_ETH_TX_BUFFER_COUNT;
loop variant M5531_ETH_TX_BUFFER_COUNT - i;
@@ loop m5531EthInitDmaDesc 1
loop unroll M5531_ETH_RX_BUFFER_COUNT;
loop variant M5531_ETH_RX_BUFFER_COUNT - i;
@@ loop m5531EthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ contract m5531EthInit
requires \valid(interface);
exits \false;
@@ contract m5531EthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract m5531EthInitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract m5531EthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract m5531EthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract m5531EthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract EMAC0_IRQHandler
terminates \true; exits \false;
@@ contract m5531EthEventHandler
requires \valid(interface);
exits \false;
@@ contract m5531EthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract m5531EthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract m5531EthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract m5531EthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract m5531EthWritePhyReg
exits \false;
@@ contract m5531EthReadPhyReg
exits \false;
