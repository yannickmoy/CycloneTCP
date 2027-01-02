# wait loops (no termination claim): mpfsxxxEth2EventHandler mpfsxxxEth2WritePhyReg mpfsxxxEth2ReadPhyReg
@@ loop mpfsxxxEth2InitBufferDesc 0
loop unroll MPFSXXX_ETH2_TX_BUFFER_COUNT;
loop variant MPFSXXX_ETH2_TX_BUFFER_COUNT - i;
@@ loop mpfsxxxEth2InitBufferDesc 1
loop unroll MPFSXXX_ETH2_RX_BUFFER_COUNT;
loop variant MPFSXXX_ETH2_RX_BUFFER_COUNT - i;
@@ loop mpfsxxxEth2InitBufferDesc 2
loop unroll MPFSXXX_ETH2_DUMMY_BUFFER_COUNT;
loop variant MPFSXXX_ETH2_DUMMY_BUFFER_COUNT - i;
@@ loop mpfsxxxEth2InitBufferDesc 3
loop unroll MPFSXXX_ETH2_DUMMY_BUFFER_COUNT;
loop variant MPFSXXX_ETH2_DUMMY_BUFFER_COUNT - i;
@@ before mpfsxxxEth2ReceivePacket "length = 0;"
split sofIndex;
@@ before mpfsxxxEth2ReceivePacket "if(eofIndex != UINT_MAX)"
split eofIndex==0xFFFFFFFF;
@@ loop mpfsxxxEth2ReceivePacket 0
loop unroll MPFSXXX_ETH2_RX_BUFFER_COUNT;
loop invariant size<=ETH_MAX_FRAME_SIZE && rxBufferIndex<MPFSXXX_ETH2_RX_BUFFER_COUNT;
loop variant MPFSXXX_ETH2_RX_BUFFER_COUNT - i;
@@ before mpfsxxxEth2ReceivePacket "if(length > 0)"
merge sofIndex;
@@ loop mpfsxxxEth2ReceivePacket 1
loop unroll MPFSXXX_ETH2_RX_BUFFER_COUNT;
loop invariant room: length+size<=ETH_MAX_FRAME_SIZE;
loop invariant place: rxBufferIndex<MPFSXXX_ETH2_RX_BUFFER_COUNT;
loop variant j - i;
@@ before mpfsxxxEth2ReceivePacket "if(length > 0)"
assert total: length<=ETH_MAX_FRAME_SIZE;
@@ loop mpfsxxxEth2UpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ contract mpfsxxxEth2Init
requires \valid(interface);
terminates \true; exits \false;
@@ contract mpfsxxxEth2InitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract mpfsxxxEth2InitBufferDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract mpfsxxxEth2Tick
requires \valid(interface);
terminates \true; exits \false;
@@ contract mpfsxxxEth2EnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract mpfsxxxEth2DisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract mac1_int_plic_IRQHandler
terminates \true; exits \false;
@@ contract mpfsxxxEth2EventHandler
requires \valid(interface);
exits \false;
@@ contract mpfsxxxEth2SendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract mpfsxxxEth2ReceivePacket
requires \valid(interface);
requires rxBufferIndex<MPFSXXX_ETH2_RX_BUFFER_COUNT;
terminates \true; exits \false;
@@ contract mpfsxxxEth2UpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract mpfsxxxEth2UpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract mpfsxxxEth2WritePhyReg
exits \false;
@@ contract mpfsxxxEth2ReadPhyReg
exits \false;
