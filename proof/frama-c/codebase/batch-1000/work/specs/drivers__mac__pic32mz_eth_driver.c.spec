# wait loops (no termination claim): pic32mzEthInit pic32mzEthEventHandler pic32mzEthWritePhyReg pic32mzEthReadPhyReg
@@ loop pic32mzEthInitBufferDesc 0
loop unroll PIC32MZ_ETH_TX_BUFFER_COUNT;
loop variant PIC32MZ_ETH_TX_BUFFER_COUNT - i;
@@ loop pic32mzEthInitBufferDesc 1
loop unroll PIC32MZ_ETH_RX_BUFFER_COUNT;
loop variant PIC32MZ_ETH_RX_BUFFER_COUNT - i;
@@ loop pic32mzEthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop pic32mzEthWritePhyReg 0
loop variant 16 - i;
@@ loop pic32mzEthReadPhyReg 0
loop variant 16 - i;
@@ loop pic32mzEthCalcCrc 0
loop variant length - i;
@@ loop pic32mzEthCalcCrc 1
loop variant 8 - j;
@@ contract pic32mzEthInit
requires \valid(interface);
exits \false;
@@ contract pic32mzEthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32mzEthInitBufferDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32mzEthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32mzEthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32mzEthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32mzEthIrqHandler
terminates \true; exits \false;
@@ contract pic32mzEthEventHandler
requires \valid(interface);
exits \false;
@@ contract pic32mzEthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract pic32mzEthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32mzEthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32mzEthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32mzEthWritePhyReg
exits \false;
@@ contract pic32mzEthReadPhyReg
exits \false;
@@ contract pic32mzEthCalcCrc
requires \valid_read((uint8_t *)data+(0..length-1)) && \initialized((uint8_t *)data+(0..length-1));
terminates \true; exits \false;
