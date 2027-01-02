/* Hardware assumption: the TX completion pointer register returns the address of one of the driver's own TX descriptors. */
static uint32_t *proofTxcp(void);
#undef EMAC_TXCP_R
#define EMAC_TXCP_R(n) (*proofTxcp())
#define PROOF_AFTER static uint32_t proofTxcpReg; static uint32_t *proofTxcp(void) { proofTxcpReg = (uint32_t) &txBufferDesc[Frama_C_interval(0, RM57_ETH_TX_BUFFER_COUNT - 1)]; return &proofTxcpReg; }
