# wait loops (no termination claim): m2sxxxEthEventHandler m2sxxxEthWritePhyReg m2sxxxEthReadPhyReg
@@ loop m2sxxxEthInitDmaDesc 0
loop unroll M2SXXX_ETH_TX_BUFFER_COUNT;
loop variant M2SXXX_ETH_TX_BUFFER_COUNT - i;
@@ loop m2sxxxEthInitDmaDesc 1
loop unroll M2SXXX_ETH_RX_BUFFER_COUNT;
loop variant M2SXXX_ETH_RX_BUFFER_COUNT - i;
@@ contract m2sxxxEthInit
requires \valid(interface);
terminates \true; exits \false;
@@ contract m2sxxxEthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract m2sxxxEthInitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract m2sxxxEthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract m2sxxxEthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract m2sxxxEthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract EthernetMAC_IRQHandler
terminates \true; exits \false;
@@ contract m2sxxxEthEventHandler
requires \valid(interface);
exits \false;
@@ contract m2sxxxEthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract m2sxxxEthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract m2sxxxEthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract m2sxxxEthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract m2sxxxEthWritePhyReg
exits \false;
@@ contract m2sxxxEthReadPhyReg
exits \false;
