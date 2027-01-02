# wait loops (no termination claim): gd32h7xxEth1Init gd32h7xxEth1EventHandler gd32h7xxEth1WritePhyReg gd32h7xxEth1ReadPhyReg
@@ loop gd32h7xxEth1InitDmaDesc 0
loop unroll GD32H7XX_ETH1_TX_BUFFER_COUNT;
loop variant GD32H7XX_ETH1_TX_BUFFER_COUNT - i;
@@ loop gd32h7xxEth1InitDmaDesc 1
loop unroll GD32H7XX_ETH1_RX_BUFFER_COUNT;
loop variant GD32H7XX_ETH1_RX_BUFFER_COUNT - i;
@@ loop gd32h7xxEth1UpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop gd32h7xxEth1CalcCrc 0
loop variant length - i;
@@ loop gd32h7xxEth1CalcCrc 1
loop variant 8 - j;
@@ contract gd32h7xxEth1Init
requires \valid(interface);
exits \false;
@@ contract gd32h7xxEth1InitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract gd32h7xxEth1InitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract gd32h7xxEth1Tick
requires \valid(interface);
terminates \true; exits \false;
@@ contract gd32h7xxEth1EnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract gd32h7xxEth1DisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ENET0_IRQHandler
terminates \true; exits \false;
@@ contract gd32h7xxEth1EventHandler
requires \valid(interface);
exits \false;
@@ contract gd32h7xxEth1SendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract gd32h7xxEth1ReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract gd32h7xxEth1UpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract gd32h7xxEth1UpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract gd32h7xxEth1WritePhyReg
exits \false;
@@ contract gd32h7xxEth1ReadPhyReg
exits \false;
@@ contract gd32h7xxEth1CalcCrc
requires \valid_read((uint8_t *)data+(0..length-1)) && \initialized((uint8_t *)data+(0..length-1));
terminates \true; exits \false;
