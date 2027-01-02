#include "core/net.h"
#include "ppp/ppp.h"
#include "ppp/ppp_hdlc.h"
#include "os.h"
/* Interrupt masking intrinsics: no effect on program memory. */
/*@ terminates \true; exits \false; assigns \nothing; */ extern void __disable_irq(void);
/*@ terminates \true; exits \false; assigns \nothing; */ extern void __enable_irq(void);
/* UART callbacks: any function that returns and leaves the stack's memory alone. */
/*@ terminates \true; exits \false; assigns \result \from \nothing; */ extern error_t proofUartInit(void);
/*@ terminates \true; exits \false; assigns \nothing; */ extern void proofUartEnableIrq(void);
/*@ terminates \true; exits \false; assigns \nothing; */ extern void proofUartStartTx(void);
/*@ predicate pppIni(PppContext *c) = \initialized(&c->txWriteIndex) && \initialized(&c->txReadIndex) && \initialized(&c->txBufferLen)
      && \initialized(&c->rxWriteIndex) && \initialized(&c->rxReadIndex) && \initialized(&c->rxBufferLen) && \initialized(&c->rxFrameCount);
    predicate pppIdx(PppContext *c) = c->txWriteIndex < PPP_TX_BUFFER_SIZE && c->txReadIndex < PPP_TX_BUFFER_SIZE
      && c->rxWriteIndex < PPP_RX_BUFFER_SIZE && c->rxReadIndex < PPP_RX_BUFFER_SIZE;
    predicate pppQueues(PppContext *c) = \valid(c) && pppIni(c) && pppIdx(c);
    predicate pppIface(NetInterface *i) = \valid(i) && \initialized(&i->pppContext) && \valid(i->pppContext) && \separated(i, i->pppContext); */
/* Packet delivery to the stack: reads the frame; may change the stack but not the HDLC queues (assumed). */
/*@ requires \valid(interface) && \valid(packet+(0..length-1)) && \valid(ancillary);
    requires \initialized(packet+(0..length-1));
    terminates \true; exits \false; assigns packet[0..length-1] \from packet[0..length-1]; assigns *ancillary \from *ancillary; ensures \initialized(packet+(0..length-1)); */
void nicProcessPacket(NetInterface *interface, uint8_t *packet, size_t length, NetRxAncillary *ancillary);
/*@ predicate chunkOk(ChunkDesc *c) = \valid_read(c) && \initialized(&c->address) && \initialized(&c->length)
      && \valid_read((uint8_t *)c->address+(0..c->length-1)) && \initialized((uint8_t *)c->address+(0..c->length-1));
    predicate bufferOk(NetBuffer *b) = \valid_read(&b->chunkCount) && \initialized(&b->chunkCount)
      && \forall integer k; 0<=k<b->chunkCount ==> chunkOk(&b->chunk[k]); */
/*@ requires bufferOk((NetBuffer *)buffer); terminates \true; exits \false; assigns \result \from indirect:offset, indirect:length, buffer->chunk[0..buffer->chunkCount-1].address;
    ensures first_chunk: buffer->chunkCount>0 && offset<buffer->chunk[0].length && offset+length<=buffer->chunk[0].length ==> \result==(uint8_t *)buffer->chunk[0].address+offset; */
void *netBufferAt(const NetBuffer *buffer, size_t offset, size_t length);
/* A null or short frame is reported as an error and leaves protocol alone. */
/*@ requires \valid(protocol) && \valid_read(frame+(0..length-1)) && \initialized(frame+(0..length-1)); terminates \true; exits \false; assigns *protocol \from frame[0..length-1]; assigns \result \from frame[0..length-1]; ensures \initialized(protocol); */
size_t pppParseFrameHeader(const uint8_t *frame, size_t length, uint16_t *protocol);
