# wait loops (no termination claim): ra8EthEventHandler
@@ loop ra8EthInitDmaDesc 0
loop unroll RA8_ETH_TX_BUFFER_COUNT;
loop variant RA8_ETH_TX_BUFFER_COUNT - i;
@@ loop ra8EthInitDmaDesc 1
loop unroll RA8_ETH_RX_BUFFER_COUNT;
loop variant RA8_ETH_RX_BUFFER_COUNT - i;
@@ loop ra8EthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop ra8EthWriteSmi 0
loop variant length;
@@ loop ra8EthReadSmi 0
loop variant length;
@@ contract ra8EthInit
requires \valid(interface);
terminates \true; exits \false;
@@ contract ra8EthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract ra8EthInitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract ra8EthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract ra8EthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ra8EthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract EDMAC0_EINT_IRQHandler
terminates \true; exits \false;
@@ contract ra8EthEventHandler
requires \valid(interface);
exits \false;
@@ contract ra8EthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract ra8EthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract ra8EthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract ra8EthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract ra8EthWritePhyReg
terminates \true; exits \false;
@@ contract ra8EthReadPhyReg
terminates \true; exits \false;
@@ contract ra8EthWriteSmi
terminates \true; exits \false;
@@ contract ra8EthReadSmi
terminates \true; exits \false;
