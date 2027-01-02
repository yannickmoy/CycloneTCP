# wait loops (no termination claim): gd32h7xxEth2Init gd32h7xxEth2EventHandler gd32h7xxEth2WritePhyReg gd32h7xxEth2ReadPhyReg
@@ loop gd32h7xxEth2InitDmaDesc 0
loop unroll GD32H7XX_ETH2_TX_BUFFER_COUNT;
loop variant GD32H7XX_ETH2_TX_BUFFER_COUNT - i;
@@ loop gd32h7xxEth2InitDmaDesc 1
loop unroll GD32H7XX_ETH2_RX_BUFFER_COUNT;
loop variant GD32H7XX_ETH2_RX_BUFFER_COUNT - i;
@@ loop gd32h7xxEth2UpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop gd32h7xxEth2CalcCrc 0
loop variant length - i;
@@ loop gd32h7xxEth2CalcCrc 1
loop variant 8 - j;
@@ contract gd32h7xxEth2Init
requires \valid(interface);
exits \false;
@@ contract gd32h7xxEth2InitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract gd32h7xxEth2InitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract gd32h7xxEth2Tick
requires \valid(interface);
terminates \true; exits \false;
@@ contract gd32h7xxEth2EnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract gd32h7xxEth2DisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ENET1_IRQHandler
terminates \true; exits \false;
@@ contract gd32h7xxEth2EventHandler
requires \valid(interface);
exits \false;
@@ contract gd32h7xxEth2SendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract gd32h7xxEth2ReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract gd32h7xxEth2UpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract gd32h7xxEth2UpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract gd32h7xxEth2WritePhyReg
exits \false;
@@ contract gd32h7xxEth2ReadPhyReg
exits \false;
@@ contract gd32h7xxEth2CalcCrc
requires \valid_read((uint8_t *)data+(0..length-1)) && \initialized((uint8_t *)data+(0..length-1));
terminates \true; exits \false;
