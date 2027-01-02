# wait loops (no termination claim): pic32ckEthInit pic32ckEthEventHandler pic32ckEthWritePhyReg pic32ckEthReadPhyReg
@@ loop pic32ckEthInitBufferDesc 0
loop unroll PIC32CK_ETH_TX_BUFFER_COUNT;
loop variant PIC32CK_ETH_TX_BUFFER_COUNT - i;
@@ loop pic32ckEthInitBufferDesc 1
loop unroll PIC32CK_ETH_RX_BUFFER_COUNT;
loop variant PIC32CK_ETH_RX_BUFFER_COUNT - i;
@@ before pic32ckEthReceivePacket "length = 0;"
split sofIndex;
@@ before pic32ckEthReceivePacket "if(eofIndex != UINT_MAX)"
split eofIndex==0xFFFFFFFF;
@@ loop pic32ckEthReceivePacket 0
loop unroll PIC32CK_ETH_RX_BUFFER_COUNT;
loop invariant size<=ETH_MAX_FRAME_SIZE && rxBufferIndex<PIC32CK_ETH_RX_BUFFER_COUNT;
loop variant PIC32CK_ETH_RX_BUFFER_COUNT - i;
@@ before pic32ckEthReceivePacket "if(length > 0)"
merge sofIndex;
@@ loop pic32ckEthReceivePacket 1
loop unroll PIC32CK_ETH_RX_BUFFER_COUNT;
loop invariant room: length+size<=ETH_MAX_FRAME_SIZE;
loop invariant place: rxBufferIndex<PIC32CK_ETH_RX_BUFFER_COUNT;
loop variant j - i;
@@ before pic32ckEthReceivePacket "if(length > 0)"
assert total: length<=ETH_MAX_FRAME_SIZE;
@@ loop pic32ckEthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ contract pic32ckEthInit
requires \valid(interface);
exits \false;
@@ contract pic32ckEthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32ckEthInitBufferDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32ckEthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32ckEthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32ckEthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ETH_Handler
terminates \true; exits \false;
@@ contract pic32ckEthEventHandler
requires \valid(interface);
exits \false;
@@ contract pic32ckEthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract pic32ckEthReceivePacket
requires \valid(interface);
requires rxBufferIndex<PIC32CK_ETH_RX_BUFFER_COUNT;
terminates \true; exits \false;
@@ contract pic32ckEthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32ckEthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract pic32ckEthWritePhyReg
exits \false;
@@ contract pic32ckEthReadPhyReg
exits \false;
