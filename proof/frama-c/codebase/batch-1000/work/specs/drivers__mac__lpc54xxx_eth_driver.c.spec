# wait loops (no termination claim): lpc54xxxEthInit lpc54xxxEthEventHandler lpc54xxxEthWritePhyReg lpc54xxxEthReadPhyReg
@@ loop lpc54xxxEthInitDmaDesc 0
loop unroll LPC54XXX_ETH_TX_BUFFER_COUNT;
loop variant LPC54XXX_ETH_TX_BUFFER_COUNT - i;
@@ loop lpc54xxxEthInitDmaDesc 1
loop unroll LPC54XXX_ETH_RX_BUFFER_COUNT;
loop variant LPC54XXX_ETH_RX_BUFFER_COUNT - i;
@@ loop lpc54xxxEthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ contract lpc54xxxEthInit
requires \valid(interface);
exits \false;
@@ contract lpc54xxxEthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc54xxxEthInitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc54xxxEthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc54xxxEthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc54xxxEthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ETHERNET_IRQHandler
terminates \true; exits \false;
@@ contract lpc54xxxEthEventHandler
requires \valid(interface);
exits \false;
@@ contract lpc54xxxEthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract lpc54xxxEthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc54xxxEthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc54xxxEthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract lpc54xxxEthWritePhyReg
exits \false;
@@ contract lpc54xxxEthReadPhyReg
exits \false;
