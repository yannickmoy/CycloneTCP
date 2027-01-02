# wait loops (no termination claim): msp432e4EthInit msp432e4EthEventHandler msp432e4EthWritePhyReg msp432e4EthReadPhyReg msp432e4EthDumpPhyReg
@@ loop msp432e4EthInitDmaDesc 0
loop unroll MSP432E4_ETH_TX_BUFFER_COUNT;
loop variant MSP432E4_ETH_TX_BUFFER_COUNT - i;
@@ loop msp432e4EthInitDmaDesc 1
loop unroll MSP432E4_ETH_RX_BUFFER_COUNT;
loop variant MSP432E4_ETH_RX_BUFFER_COUNT - i;
@@ loop msp432e4EthUpdateMacAddrFilter 0
loop variant MAC_ADDR_FILTER_SIZE - i;
@@ loop msp432e4EthDumpPhyReg 0
loop variant 32 - i;
@@ loop msp432e4EthCalcCrc 0
loop variant length - i;
@@ loop msp432e4EthCalcCrc 1
loop variant 8 - j;
@@ contract msp432e4EthInit
requires \valid(interface);
exits \false;
@@ contract msp432e4EthInitGpio
requires \valid(interface);
terminates \true; exits \false;
@@ contract msp432e4EthInitDmaDesc
requires \valid(interface);
terminates \true; exits \false;
@@ contract msp432e4EthTick
requires \valid(interface);
terminates \true; exits \false;
@@ contract msp432e4EthEnableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract msp432e4EthDisableIrq
requires \valid(interface);
terminates \true; exits \false;
@@ contract msp432e4EthEventHandler
requires \valid(interface);
exits \false;
@@ contract msp432e4EthSendPacket
requires \valid(interface);
requires \valid_read(buffer);
terminates \true; exits \false;
@@ contract msp432e4EthReceivePacket
requires \valid(interface);
terminates \true; exits \false;
@@ contract msp432e4EthUpdateMacAddrFilter
requires \valid(interface);
terminates \true; exits \false;
@@ contract msp432e4EthUpdateMacConfig
requires \valid(interface);
terminates \true; exits \false;
@@ contract msp432e4EthWritePhyReg
exits \false;
@@ contract msp432e4EthReadPhyReg
exits \false;
@@ contract msp432e4EthDumpPhyReg
exits \false;
@@ contract msp432e4EthCalcCrc
requires \valid_read((uint8_t *)data+(0..length-1)) && \initialized((uint8_t *)data+(0..length-1));
terminates \true; exits \false;
