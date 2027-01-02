/* These two ring positions are written by software only, so they behave as ordinary memory. */
static uint32_t proofTxProduce, proofRxConsume;
#undef MAC_TXPRODUCEINDEX
#define MAC_TXPRODUCEINDEX proofTxProduce
#undef MAC_RXCONSUMEINDEX
#define MAC_RXCONSUMEINDEX proofRxConsume
