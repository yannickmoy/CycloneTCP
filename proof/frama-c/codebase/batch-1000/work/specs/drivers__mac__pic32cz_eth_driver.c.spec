# wait loops (no termination claim): pic32czEthInit pic32czEthInitGpio pic32czEthEventHandler pic32czEthWritePhyReg pic32czEthReadPhyReg
@@ loop pic32czEthInitBufferDesc 0
loop unroll PIC32CZ_ETH_TX_BUFFER_COUNT;
loop variant PIC32CZ_ETH_TX_BUFFER_COUNT - i;
@@ loop pic32czEthInitBufferDesc 1
loop unroll PIC32CZ_ETH_RX_BUFFER_COUNT;
loop variant PIC32CZ_ETH_RX_BUFFER_COUNT - i;
@@ loop pic32czEthInitBufferDesc 2
loop unroll PIC32CZ_ETH_DUMMY_BUFFER_COUNT;
loop variant PIC32CZ_ETH_DUMMY_BUFFER_COUNT - i;
@@ loop pic32czEthInitBufferDesc 3
loop unroll PIC32CZ_ETH_DUMMY_BUFFER_COUNT;
loop variant PIC32CZ_ETH_DUMMY_BUFFER_COUNT - i;
@@ before pic32czEthReceivePacket "length = 0;"
split sofIndex;
@@ before pic32czEthReceivePacket "if(eofIndex != UINT_MAX)"
split eofIndex==0xFFFFFFFF;
@@ loop pic32czEthReceivePacket 0
loop unroll PIC32CZ_ETH_RX_BUFFER_COUNT;
loop invariant size<=ETH_MAX_FRAME_SIZE && rxBufferIndex<PIC32CZ_ETH_RX_BUFFER_COUNT;
loop variant PIC32CZ_ETH_RX_BUFFER_COUNT - i;
@@ before pic32czEthReceivePacket "if(length > 0)"
merge sofIndex;
@@ loop pic32czEthReceivePacket 1
loop unroll PIC32CZ_ETH_RX_BUFFER_COUNT;
loop invariant room: length+size<=ETH_MAX_FRAME_SIZE;
loop invariant place: rxBufferIndex<PIC32CZ_ETH_RX_BUFFER_COUNT;
loop variant j - i;
@@ before pic32czEthReceivePacket "if(length > 0)"
assert total: length<=ETH_MAX_FRAME_SIZE;
@@ loop pic32czEthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ contract pic32czEthInit
requires \valid(interface);
exits \false;
@@ contract pic32czEthInitGpio
requires \valid(interface);
exits \false;
@@ contract pic32czEthInitBufferDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32czEthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32czEthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32czEthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32czEthEventHandler
requires \valid(interface);
exits \false;
@@ contract pic32czEthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract pic32czEthReceivePacket
requires \valid(interface);
requires rxBufferIndex<PIC32CZ_ETH_RX_BUFFER_COUNT;
terminates \true; exits \false;
@@ contract pic32czEthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32czEthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32czEthWritePhyReg
exits \false;
@@ contract pic32czEthReadPhyReg
exits \false;
