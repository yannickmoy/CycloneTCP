# wait loops (no termination claim): pic32cxEthEventHandler pic32cxEthWritePhyReg pic32cxEthReadPhyReg
@@ loop pic32cxEthInitBufferDesc 0
loop unroll PIC32CX_ETH_TX_BUFFER_COUNT;
loop variant PIC32CX_ETH_TX_BUFFER_COUNT - i;
@@ loop pic32cxEthInitBufferDesc 1
loop unroll PIC32CX_ETH_RX_BUFFER_COUNT;
loop variant PIC32CX_ETH_RX_BUFFER_COUNT - i;
@@ before pic32cxEthReceivePacket "length = 0;"
split sofIndex;
@@ before pic32cxEthReceivePacket "if(eofIndex != UINT_MAX)"
split eofIndex==0xFFFFFFFF;
@@ loop pic32cxEthReceivePacket 0
loop unroll PIC32CX_ETH_RX_BUFFER_COUNT;
loop invariant size<=ETH_MAX_FRAME_SIZE && rxBufferIndex<PIC32CX_ETH_RX_BUFFER_COUNT;
loop variant PIC32CX_ETH_RX_BUFFER_COUNT - i;
@@ before pic32cxEthReceivePacket "if(length > 0)"
merge sofIndex;
@@ loop pic32cxEthReceivePacket 1
loop unroll PIC32CX_ETH_RX_BUFFER_COUNT;
loop invariant room: length+size<=ETH_MAX_FRAME_SIZE;
loop invariant place: rxBufferIndex<PIC32CX_ETH_RX_BUFFER_COUNT;
loop variant j - i;
@@ before pic32cxEthReceivePacket "if(length > 0)"
assert total: length<=ETH_MAX_FRAME_SIZE;
@@ loop pic32cxEthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ contract pic32cxEthInit
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32cxEthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32cxEthInitBufferDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32cxEthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32cxEthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32cxEthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract GMAC_Handler
terminates \true; exits \false;
@@ contract pic32cxEthEventHandler
requires \valid(interface);
exits \false;
@@ contract pic32cxEthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract pic32cxEthReceivePacket
requires \valid(interface);
requires rxBufferIndex<PIC32CX_ETH_RX_BUFFER_COUNT;
terminates \true; exits \false;
@@ contract pic32cxEthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32cxEthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32cxEthWritePhyReg
exits \false;
@@ contract pic32cxEthReadPhyReg
exits \false;
