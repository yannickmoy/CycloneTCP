# wait loops (no termination claim): pic32mxEthInit pic32mxEthEventHandler pic32mxEthWritePhyReg pic32mxEthReadPhyReg
@@ loop pic32mxEthInitBufferDesc 0
loop unroll PIC32MX_ETH_TX_BUFFER_COUNT;
loop variant PIC32MX_ETH_TX_BUFFER_COUNT - i;
@@ loop pic32mxEthInitBufferDesc 1
loop unroll PIC32MX_ETH_RX_BUFFER_COUNT;
loop variant PIC32MX_ETH_RX_BUFFER_COUNT - i;
@@ loop pic32mxEthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop pic32mxEthCalcCrc 0
loop variant length - i;
@@ loop pic32mxEthCalcCrc 1
loop variant 8 - j;
@@ contract pic32mxEthInit
requires \valid(interface);
exits \false;
@@ contract pic32mxEthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32mxEthInitBufferDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32mxEthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32mxEthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32mxEthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32mxEthIrqHandler
terminates \true; exits \false;
@@ contract pic32mxEthEventHandler
requires \valid(interface);
exits \false;
@@ contract pic32mxEthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract pic32mxEthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32mxEthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32mxEthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32mxEthWritePhyReg
exits \false;
@@ contract pic32mxEthReadPhyReg
exits \false;
@@ contract pic32mxEthCalcCrc
requires \valid_read((uint8_t *)data+(0..length-1)) && \initialized((uint8_t *)data+(0..length-1));
terminates \true; exits \false;
