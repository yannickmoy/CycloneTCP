# wait loops (no termination claim): esp32EthInit esp32EthEventHandler esp32EthWritePhyReg esp32EthReadPhyReg
@@ loop esp32EthInitDmaDesc 0
loop unroll ESP32_ETH_TX_BUFFER_COUNT;
loop variant ESP32_ETH_TX_BUFFER_COUNT - i;
@@ loop esp32EthInitDmaDesc 1
loop unroll ESP32_ETH_RX_BUFFER_COUNT;
loop variant ESP32_ETH_RX_BUFFER_COUNT - i;
@@ loop esp32EthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ contract esp32EthInit
requires \valid(interface);
exits \false;
@@ contract esp32EthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract esp32EthInitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract esp32EthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract esp32EthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract esp32EthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract esp32EthIrqHandler
terminates \true; exits \false;
@@ contract esp32EthEventHandler
requires \valid(interface);
exits \false;
@@ contract esp32EthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract esp32EthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract esp32EthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract esp32EthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract esp32EthWritePhyReg
exits \false;
@@ contract esp32EthReadPhyReg
exits \false;
