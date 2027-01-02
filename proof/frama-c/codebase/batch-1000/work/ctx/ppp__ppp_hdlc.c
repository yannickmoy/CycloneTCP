/* One interface and PPP context with arbitrary queue positions; every function of the file is called on it. */
#include <__fc_builtin.h>
static PppContext ctx; static NetInterface nif; static NetContext net; static UartDriver uart = {proofUartInit, proofUartEnableIrq, NULL, proofUartStartTx};
static union { NetBuffer b; uint8_t raw[sizeof(NetBuffer) + 2 * sizeof(ChunkDesc)]; } nb; static uint8_t d1[64], d2[64]; static char_t at[64];
static void any(void)
{
   Frama_C_make_unknown((char *) &ctx, sizeof(ctx));
   ctx.txWriteIndex = Frama_C_interval(0, PPP_TX_BUFFER_SIZE - 1); ctx.txReadIndex = Frama_C_interval(0, PPP_TX_BUFFER_SIZE - 1);
   ctx.rxWriteIndex = Frama_C_interval(0, PPP_RX_BUFFER_SIZE - 1); ctx.rxReadIndex = Frama_C_interval(0, PPP_RX_BUFFER_SIZE - 1);
   ctx.rxBufferLen = Frama_C_interval(1, PPP_RX_BUFFER_SIZE); ctx.rxFrameCount = Frama_C_interval(0, 3);
}
void eva_main(void)
{
   int_t c; NetTxAncillary anc = {0}; nif.pppContext = &ctx; nif.netContext = &net; nif.uartDriver = &uart; any();
   if(Frama_C_interval(0, 1)) pppHdlcDriverInit(&nif);
   any(); pppHdlcDriverTick(&nif); pppHdlcDriverEnableIrq(&nif); pppHdlcDriverDisableIrq(&nif); pppHdlcDriverUpdateMacAddrFilter(&nif);
   Frama_C_make_unknown((char *) d1, 64); Frama_C_make_unknown((char *) d2, 64); Frama_C_make_unknown(at, 63); at[63] = 0;
   nb.b.chunkCount = 2; nb.b.maxChunkCount = 2; nb.b.chunk[0].address = d1; nb.b.chunk[0].length = 64; nb.b.chunk[1].address = d2; nb.b.chunk[1].length = Frama_C_interval(0, 64);
   pppHdlcDriverSendPacket(&nif, &nb.b, Frama_C_interval(0, 60), &anc);
   any(); pppHdlcDriverEventHandler(&nif); any(); pppHdlcDriverReceivePacket(&nif);
   any(); pppHdlcDriverSendAtCommand(&nif, at); any(); pppHdlcDriverReceiveAtCommand(&nif, at, Frama_C_interval(0, 64));
   any(); pppHdlcDriverReadTxQueue(&nif, &c); any(); pppHdlcDriverWriteRxQueue(&nif, Frama_C_interval(0, 255)); any(); pppHdlcDriverWriteTxQueue(&ctx, Frama_C_interval(0, 255));
   any(); pppHdlcDriverReadRxQueue(&ctx); pppHdlcDriverPurgeTxBuffer(&ctx); pppHdlcDriverPurgeRxBuffer(&ctx);
}
