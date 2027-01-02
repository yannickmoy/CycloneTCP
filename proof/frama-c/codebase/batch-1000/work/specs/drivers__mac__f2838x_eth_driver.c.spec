# wait loops (no termination claim): f2838xEthInit f2838xEthEventHandler f2838xEthWritePhyReg f2838xEthReadPhyReg
@@ loop f2838xEthInitDmaDesc 0
loop unroll F2838X_ETH_TX_BUFFER_COUNT;
loop variant F2838X_ETH_TX_BUFFER_COUNT - i;
@@ loop f2838xEthInitDmaDesc 1
loop unroll F2838X_ETH_RX_BUFFER_COUNT;
loop variant F2838X_ETH_RX_BUFFER_COUNT - i;
@@ loop f2838xEthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop f2838xEthCalcCrc 0
loop variant length - i;
@@ loop f2838xEthCalcCrc 1
loop variant 8 - j;
@@ contract f2838xEthInit
requires \valid(interface);
exits \false;
@@ contract f2838xEthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract f2838xEthInitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract f2838xEthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract f2838xEthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract f2838xEthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract f2838xEthIrqHandler
terminates \true; exits \false;
@@ contract f2838xEthEventHandler
requires \valid(interface);
exits \false;
@@ contract f2838xEthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract f2838xEthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract f2838xEthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract f2838xEthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract f2838xEthWritePhyReg
exits \false;
@@ contract f2838xEthReadPhyReg
exits \false;
@@ contract f2838xEthCalcCrc
requires \valid_read((uint8_t *)data+(0..length-1)) && \initialized((uint8_t *)data+(0..length-1));
terminates \true; exits \false;
