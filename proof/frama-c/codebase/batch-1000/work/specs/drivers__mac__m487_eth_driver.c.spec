# wait loops (no termination claim): m487EthInit m487EthEventHandler m487EthWritePhyReg m487EthReadPhyReg
@@ loop m487EthInitDmaDesc 0
loop unroll M487_ETH_TX_BUFFER_COUNT;
loop variant M487_ETH_TX_BUFFER_COUNT - i;
@@ loop m487EthInitDmaDesc 1
loop unroll M487_ETH_RX_BUFFER_COUNT;
loop variant M487_ETH_RX_BUFFER_COUNT - i;
@@ loop m487EthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ contract m487EthInit
requires \valid(interface);
exits \false;
@@ contract m487EthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract m487EthInitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract m487EthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract m487EthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract m487EthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract EMAC_TX_IRQHandler
terminates \true; exits \false;
@@ contract EMAC_RX_IRQHandler
terminates \true; exits \false;
@@ contract m487EthEventHandler
requires \valid(interface);
exits \false;
@@ contract m487EthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract m487EthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract m487EthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract m487EthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract m487EthWritePhyReg
exits \false;
@@ contract m487EthReadPhyReg
exits \false;
