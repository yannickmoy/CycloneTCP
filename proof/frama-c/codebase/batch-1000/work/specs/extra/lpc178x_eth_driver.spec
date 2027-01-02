# HARDWARE ASSUMPTION (admit): TxProduceIndex and RxConsumeIndex return the value software last wrote; every write is proved in range.
@@ before lpc178xEthSendPacket "if(j == LPC_EMAC->TxConsumeIndex)"
admit hardware_index: i < LPC178X_ETH_TX_BUFFER_COUNT;
@@ before lpc178xEthSendPacket "LPC_EMAC->TxProduceIndex = i;"
assert written_index: i < LPC178X_ETH_TX_BUFFER_COUNT;
@@ before lpc178xEthReceivePacket "if(i != LPC_EMAC->RxProduceIndex)"
admit hardware_index: i < LPC178X_ETH_RX_BUFFER_COUNT;
@@ before lpc178xEthReceivePacket "LPC_EMAC->RxConsumeIndex = i;"
assert written_index: i < LPC178X_ETH_RX_BUFFER_COUNT;
