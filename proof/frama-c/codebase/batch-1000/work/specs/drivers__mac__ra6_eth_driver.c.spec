# wait loops (no termination claim): ra6EthEventHandler
@@ loop ra6EthInitDmaDesc 0
loop unroll RA6_ETH_TX_BUFFER_COUNT;
loop variant RA6_ETH_TX_BUFFER_COUNT - i;
@@ loop ra6EthInitDmaDesc 1
loop unroll RA6_ETH_RX_BUFFER_COUNT;
loop variant RA6_ETH_RX_BUFFER_COUNT - i;
@@ loop ra6EthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop ra6EthWriteSmi 0
loop variant length;
@@ loop ra6EthReadSmi 0
loop variant length;
@@ contract ra6EthInit
requires \valid(interface);
terminates \true; exits \false;
@@ contract ra6EthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract ra6EthInitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract ra6EthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract ra6EthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ra6EthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract EDMAC0_EINT_IRQHandler
terminates \true; exits \false;
@@ contract ra6EthEventHandler
requires \valid(interface);
exits \false;
@@ contract ra6EthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract ra6EthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract ra6EthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract ra6EthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract ra6EthWritePhyReg
terminates \true; exits \false;
@@ contract ra6EthReadPhyReg
terminates \true; exits \false;
@@ contract ra6EthWriteSmi
terminates \true; exits \false;
@@ contract ra6EthReadSmi
terminates \true; exits \false;
