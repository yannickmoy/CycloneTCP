# HARDWARE ASSUMPTION (admit): TxProduceIndex and RxConsumeIndex return the value software last wrote; every write is proved in range.
@@ before lpc176xEthSendPacket "if(j == LPC_EMAC->TxConsumeIndex)"
admit hardware_index: i < LPC176X_ETH_TX_BUFFER_COUNT;
@@ before lpc176xEthSendPacket "LPC_EMAC->TxProduceIndex = i;"
assert written_index: i < LPC176X_ETH_TX_BUFFER_COUNT;
@@ before lpc176xEthReceivePacket "if(i != LPC_EMAC->RxProduceIndex)"
admit hardware_index: i < LPC176X_ETH_RX_BUFFER_COUNT;
@@ before lpc176xEthReceivePacket "LPC_EMAC->RxConsumeIndex = i;"
assert written_index: i < LPC176X_ETH_RX_BUFFER_COUNT;
