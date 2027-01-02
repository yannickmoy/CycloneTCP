# wait loops (no termination claim): mpfsxxxEth1EventHandler mpfsxxxEth1WritePhyReg mpfsxxxEth1ReadPhyReg
@@ loop mpfsxxxEth1InitBufferDesc 0
loop unroll MPFSXXX_ETH1_TX_BUFFER_COUNT;
loop variant MPFSXXX_ETH1_TX_BUFFER_COUNT - i;
@@ loop mpfsxxxEth1InitBufferDesc 1
loop unroll MPFSXXX_ETH1_RX_BUFFER_COUNT;
loop variant MPFSXXX_ETH1_RX_BUFFER_COUNT - i;
@@ loop mpfsxxxEth1InitBufferDesc 2
loop unroll MPFSXXX_ETH1_DUMMY_BUFFER_COUNT;
loop variant MPFSXXX_ETH1_DUMMY_BUFFER_COUNT - i;
@@ loop mpfsxxxEth1InitBufferDesc 3
loop unroll MPFSXXX_ETH1_DUMMY_BUFFER_COUNT;
loop variant MPFSXXX_ETH1_DUMMY_BUFFER_COUNT - i;
@@ before mpfsxxxEth1ReceivePacket "length = 0;"
split sofIndex;
@@ before mpfsxxxEth1ReceivePacket "if(eofIndex != UINT_MAX)"
split eofIndex==0xFFFFFFFF;
@@ loop mpfsxxxEth1ReceivePacket 0
loop unroll MPFSXXX_ETH1_RX_BUFFER_COUNT;
loop invariant size<=ETH_MAX_FRAME_SIZE && rxBufferIndex<MPFSXXX_ETH1_RX_BUFFER_COUNT;
loop variant MPFSXXX_ETH1_RX_BUFFER_COUNT - i;
@@ before mpfsxxxEth1ReceivePacket "if(length > 0)"
merge sofIndex;
@@ loop mpfsxxxEth1ReceivePacket 1
loop unroll MPFSXXX_ETH1_RX_BUFFER_COUNT;
loop invariant room: length+size<=ETH_MAX_FRAME_SIZE;
loop invariant place: rxBufferIndex<MPFSXXX_ETH1_RX_BUFFER_COUNT;
loop variant j - i;
@@ before mpfsxxxEth1ReceivePacket "if(length > 0)"
assert total: length<=ETH_MAX_FRAME_SIZE;
@@ loop mpfsxxxEth1UpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ contract mpfsxxxEth1Init
requires \valid(interface);
terminates \true; exits \false;
@@ contract mpfsxxxEth1InitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract mpfsxxxEth1InitBufferDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract mpfsxxxEth1Tick
requires \valid(interface);
terminates \true; exits \false;
@@ contract mpfsxxxEth1EnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract mpfsxxxEth1DisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract mac0_int_plic_IRQHandler
terminates \true; exits \false;
@@ contract mpfsxxxEth1EventHandler
requires \valid(interface);
exits \false;
@@ contract mpfsxxxEth1SendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract mpfsxxxEth1ReceivePacket
requires \valid(interface);
requires rxBufferIndex<MPFSXXX_ETH1_RX_BUFFER_COUNT;
terminates \true; exits \false;
@@ contract mpfsxxxEth1UpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract mpfsxxxEth1UpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract mpfsxxxEth1WritePhyReg
exits \false;
@@ contract mpfsxxxEth1ReadPhyReg
exits \false;
