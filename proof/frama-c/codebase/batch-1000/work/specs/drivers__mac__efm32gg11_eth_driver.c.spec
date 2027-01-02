# wait loops (no termination claim): efm32gg11EthEventHandler efm32gg11EthWritePhyReg efm32gg11EthReadPhyReg
@@ loop efm32gg11EthInitBufferDesc 0
loop unroll EFM32GG11_ETH_TX_BUFFER_COUNT;
loop variant EFM32GG11_ETH_TX_BUFFER_COUNT - i;
@@ loop efm32gg11EthInitBufferDesc 1
loop unroll EFM32GG11_ETH_RX_BUFFER_COUNT;
loop variant EFM32GG11_ETH_RX_BUFFER_COUNT - i;
@@ before efm32gg11EthReceivePacket "length = 0;"
split sofIndex;
@@ before efm32gg11EthReceivePacket "if(eofIndex != UINT_MAX)"
split eofIndex==0xFFFFFFFF;
@@ loop efm32gg11EthReceivePacket 0
loop unroll EFM32GG11_ETH_RX_BUFFER_COUNT;
loop invariant size<=ETH_MAX_FRAME_SIZE && rxBufferIndex<EFM32GG11_ETH_RX_BUFFER_COUNT;
loop variant EFM32GG11_ETH_RX_BUFFER_COUNT - i;
@@ before efm32gg11EthReceivePacket "if(length > 0)"
merge sofIndex;
@@ loop efm32gg11EthReceivePacket 1
loop unroll EFM32GG11_ETH_RX_BUFFER_COUNT;
loop invariant room: length+size<=ETH_MAX_FRAME_SIZE;
loop invariant place: rxBufferIndex<EFM32GG11_ETH_RX_BUFFER_COUNT;
loop variant j - i;
@@ before efm32gg11EthReceivePacket "if(length > 0)"
assert total: length<=ETH_MAX_FRAME_SIZE;
@@ loop efm32gg11EthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ contract efm32gg11EthInit
requires \valid(interface);
terminates \true; exits \false;
@@ contract efm32gg11EthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract efm32gg11EthInitBufferDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract efm32gg11EthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract efm32gg11EthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract efm32gg11EthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ETH_IRQHandler
terminates \true; exits \false;
@@ contract efm32gg11EthEventHandler
requires \valid(interface);
exits \false;
@@ contract efm32gg11EthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract efm32gg11EthReceivePacket
requires \valid(interface);
requires rxBufferIndex<EFM32GG11_ETH_RX_BUFFER_COUNT;
terminates \true; exits \false;
@@ contract efm32gg11EthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract efm32gg11EthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract efm32gg11EthWritePhyReg
exits \false;
@@ contract efm32gg11EthReadPhyReg
exits \false;
