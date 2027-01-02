# wait loops (no termination claim): mimxrt1170Eth3Init mimxrt1170Eth3EventHandler mimxrt1170Eth3WritePhyReg mimxrt1170Eth3ReadPhyReg
@@ loop mimxrt1170Eth3InitDmaDesc 0
loop unroll MIMXRT1170_ETH3_TX_BUFFER_COUNT;
loop variant MIMXRT1170_ETH3_TX_BUFFER_COUNT - i;
@@ loop mimxrt1170Eth3InitDmaDesc 1
loop unroll MIMXRT1170_ETH3_RX_BUFFER_COUNT;
loop variant MIMXRT1170_ETH3_RX_BUFFER_COUNT - i;
@@ loop mimxrt1170Eth3UpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop mimxrt1170Eth3UpdateMacAddrFilter 1
loop variant 64 - j;
@@ contract mimxrt1170Eth3Init
requires \valid(interface);
exits \false;
@@ contract mimxrt1170Eth3InitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract mimxrt1170Eth3InitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract mimxrt1170Eth3Tick
requires \valid(interface);
terminates \true; exits \false;
@@ contract mimxrt1170Eth3EnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract mimxrt1170Eth3DisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract ENET_QOS_IRQHandler
terminates \true; exits \false;
@@ contract mimxrt1170Eth3EventHandler
requires \valid(interface);
exits \false;
@@ contract mimxrt1170Eth3SendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract mimxrt1170Eth3ReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract mimxrt1170Eth3UpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract mimxrt1170Eth3UpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract mimxrt1170Eth3WritePhyReg
exits \false;
@@ contract mimxrt1170Eth3ReadPhyReg
exits \false;
