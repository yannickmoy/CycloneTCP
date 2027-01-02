@@ contract pppHdlcDriverInit
requires pppIface(interface) && \valid(interface->pppContext);
requires uart: \valid_read(interface->uartDriver) && \initialized(&interface->uartDriver) && \initialized(&interface->uartDriver->init) && interface->uartDriver->init==proofUartInit;
terminates \true; exits \false;
assigns interface->nicTxEvent, interface->pppContext->txBufferLen, interface->pppContext->txWriteIndex, interface->pppContext->txReadIndex,
  interface->pppContext->rxBufferLen, interface->pppContext->rxWriteIndex, interface->pppContext->rxReadIndex, interface->pppContext->rxFrameCount;
ensures idx: pppIdx(interface->pppContext);
ensures ini: pppIni(interface->pppContext);
ensures \result==NO_ERROR;
@@ before pppHdlcDriverInit "interface->uartDriver->init()"
calls proofUartInit;
@@ contract pppHdlcDriverTick
terminates \true; exits \false; assigns \nothing;
@@ contract pppHdlcDriverEnableIrq
requires \valid_read(interface) && \valid_read(interface->uartDriver) && interface->uartDriver->enableIrq==proofUartEnableIrq;
requires \initialized(&interface->uartDriver) && \initialized(&interface->uartDriver->enableIrq);
terminates \true; exits \false; assigns \nothing;
@@ before pppHdlcDriverEnableIrq "interface->uartDriver->enableIrq()"
calls proofUartEnableIrq;
@@ contract pppHdlcDriverDisableIrq
terminates \true; exits \false; assigns \nothing;
@@ contract pppHdlcDriverEventHandler
requires pppIface(interface) && pppQueues(interface->pppContext);
requires \initialized(&interface->pppContext->pppPhase) && \initialized(&interface->pppContext->localConfig.accm) && \initialized(&interface->pppContext->rxBuffer[0..PPP_RX_BUFFER_SIZE-1]);
terminates \true; exits \false;
assigns interface->pppContext->frame[0..PPP_MAX_FRAME_SIZE-1], interface->pppContext->rxReadIndex, interface->pppContext->rxBufferLen, interface->pppContext->rxFrameCount;
ensures idx: pppIdx(interface->pppContext);
ensures ini: pppIni(interface->pppContext);
@@ loop pppHdlcDriverEventHandler 0
loop invariant \initialized(&context->rxBuffer[0..PPP_RX_BUFFER_SIZE-1]);
loop invariant idx: pppIdx(context);
loop invariant ini: pppIni(context);
loop invariant context->rxFrameCount<=\at(interface->pppContext->rxFrameCount,Pre);
loop assigns context->frame[0..PPP_MAX_FRAME_SIZE-1], context->rxReadIndex, context->rxBufferLen, context->rxFrameCount;
loop variant context->rxFrameCount;
@@ contract pppHdlcDriverSendPacket
requires pppIface(interface) && pppQueues(interface->pppContext) && bufferOk((NetBuffer *)buffer);
requires \initialized(&interface->pppContext->peerConfig.accm);
requires header: buffer->chunkCount>0 && offset+PPP_FRAME_HEADER_SIZE<=buffer->chunk[0].length;
requires \valid_read(interface->uartDriver) && \initialized(&interface->uartDriver) && \initialized(&interface->uartDriver->startTx) && interface->uartDriver->startTx==proofUartStartTx;
requires \separated(interface->uartDriver, interface, interface->pppContext);
requires \separated(interface->pppContext, buffer, buffer->chunk+(0..buffer->chunkCount-1));
requires \forall integer k; 0<=k<buffer->chunkCount ==> \separated(interface->pppContext, (uint8_t *)buffer->chunk[k].address+(0..buffer->chunk[k].length-1));
terminates \true; exits \false;
assigns interface->nicTxEvent, interface->pppContext->txBuffer[0..PPP_TX_BUFFER_SIZE-1], interface->pppContext->txWriteIndex, interface->pppContext->txBufferLen;
ensures idx: pppIdx(interface->pppContext);
ensures ini: pppIni(interface->pppContext);
ensures \result==NO_ERROR;
@@ loop pppHdlcDriverSendPacket 0
loop invariant idx: pppIdx(context);
loop invariant ini: pppIni(context);
loop invariant 0<=i<=buffer->chunkCount && bufferOk((NetBuffer *)buffer);
loop assigns i, j, n, p, offset, context->txBuffer[0..PPP_TX_BUFFER_SIZE-1], context->txWriteIndex, context->txBufferLen;
loop variant buffer->chunkCount-i;
@@ loop pppHdlcDriverSendPacket 1
loop invariant idx: pppIdx(context);
loop invariant ini: pppIni(context);
loop invariant 0<=j<=n && bufferOk((NetBuffer *)buffer);
loop invariant \valid_read(p+(0..n-1)) && \initialized(p+(0..n-1)) && \separated(context, p+(0..n-1));
loop assigns j, context->txBuffer[0..PPP_TX_BUFFER_SIZE-1], context->txWriteIndex, context->txBufferLen;
loop variant n-j;
@@ before pppHdlcDriverSendPacket "interface->uartDriver->startTx()"
calls proofUartStartTx;
@@ contract pppHdlcDriverReceivePacket
requires pppIface(interface) && pppQueues(interface->pppContext) && \initialized(&interface->pppContext->localConfig.accm) && \initialized(&interface->pppContext->rxBuffer[0..PPP_RX_BUFFER_SIZE-1]);
terminates \true; exits \false;
assigns interface->pppContext->frame[0..PPP_MAX_FRAME_SIZE-1], interface->pppContext->rxReadIndex, interface->pppContext->rxBufferLen;
ensures idx: pppIdx(interface->pppContext);
ensures ini: pppIni(interface->pppContext);
ensures \result==NO_ERROR;
@@ loop pppHdlcDriverReceivePacket 0
loop invariant \initialized(&context->rxBuffer[0..PPP_RX_BUFFER_SIZE-1]);
loop invariant idx: pppIdx(context);
loop invariant ini: pppIni(context);
loop invariant n<=PPP_MAX_FRAME_SIZE && \initialized(&context->frame[0..n-1]);
loop assigns n, c, escFlag, context->frame[0..PPP_MAX_FRAME_SIZE-1], context->rxReadIndex, context->rxBufferLen;
loop variant context->rxBufferLen;
@@ contract pppHdlcDriverUpdateMacAddrFilter
terminates \true; exits \false; assigns \nothing; ensures \result==NO_ERROR;
@@ contract pppHdlcDriverSendAtCommand
requires pppIface(interface) && pppQueues(interface->pppContext) && valid_read_string(data);
requires \valid_read(interface->uartDriver) && \initialized(&interface->uartDriver) && \initialized(&interface->uartDriver->startTx) && interface->uartDriver->startTx==proofUartStartTx;
requires \separated(interface->uartDriver, interface, interface->pppContext);
requires \initialized(data+(0..strlen(data))) && \separated(interface->pppContext, data+(0..strlen(data)));
terminates \true; exits \false;
assigns interface->nicTxEvent, interface->pppContext->txBuffer[0..PPP_TX_BUFFER_SIZE-1], interface->pppContext->txWriteIndex, interface->pppContext->txBufferLen;
ensures idx: pppIdx(interface->pppContext);
ensures ini: pppIni(interface->pppContext);
ensures \result==NO_ERROR;
@@ loop pppHdlcDriverSendAtCommand 0
loop invariant idx: pppIdx(context);
loop invariant ini: pppIni(context);
loop invariant 0<=i<=3006 && i<=strlen(data);
loop invariant strlen(data)==\at(strlen(data),Pre);
loop invariant valid_read_string(data) && \initialized(data+(0..strlen(data)));
loop assigns i, context->txBuffer[0..PPP_TX_BUFFER_SIZE-1], context->txWriteIndex, context->txBufferLen;
loop variant 3006-i;
@@ before pppHdlcDriverSendAtCommand "interface->uartDriver->startTx()"
calls proofUartStartTx;
@@ contract pppHdlcDriverReceiveAtCommand
requires pppIface(interface) && pppQueues(interface->pppContext) && \initialized(&interface->pppContext->rxBuffer[0..PPP_RX_BUFFER_SIZE-1]);
requires size>0 ==> \valid(data+(0..size-1));
requires \separated(data+(0..size-1), interface, interface->pppContext);
terminates \true; exits \false;
assigns data[0..size-1], interface->pppContext->rxReadIndex, interface->pppContext->rxBufferLen;
ensures idx: pppIdx(interface->pppContext);
ensures ini: pppIni(interface->pppContext);
@@ loop pppHdlcDriverReceiveAtCommand 0
loop invariant idx: pppIdx(context);
loop invariant ini: pppIni(context);
loop invariant 0<=i<=n && k<PPP_RX_BUFFER_SIZE;
loop invariant !valid ==> (i==0 || i<size);
loop invariant \initialized(&valid) && (!valid && i>0 ==> \initialized(data+(0..i)));
loop assigns i, k, valid, data[0..size-1];
loop variant n-i;
@@ contract pppHdlcDriverPurgeTxBuffer
requires pppQueues(context);
terminates \true; exits \false; assigns context->txBufferLen, context->txWriteIndex, context->txReadIndex;
ensures idx: pppIdx(context);
ensures ini: pppIni(context);
ensures \result==NO_ERROR && context->txBufferLen==0;
@@ contract pppHdlcDriverPurgeRxBuffer
requires pppQueues(context);
terminates \true; exits \false; assigns context->rxBufferLen, context->rxWriteIndex, context->rxReadIndex, context->rxFrameCount;
ensures idx: pppIdx(context);
ensures ini: pppIni(context);
ensures \result==NO_ERROR && context->rxBufferLen==0;
@@ contract pppHdlcDriverWriteTxQueue
requires pppQueues(context);
terminates \true; exits \false;
assigns context->txBuffer[context->txWriteIndex], context->txWriteIndex, context->txBufferLen;
ensures idx: pppIdx(context);
ensures ini: pppIni(context);
@@ contract pppHdlcDriverReadRxQueue
requires pppQueues(context) && \initialized(&context->rxBuffer[context->rxReadIndex]) && context->rxBufferLen>0;
terminates \true; exits \false;
assigns context->rxReadIndex, context->rxBufferLen;
ensures idx: pppIdx(context);
ensures ini: pppIni(context);
ensures context->rxBufferLen==\old(context->rxBufferLen)-1;
@@ contract pppHdlcDriverReadTxQueue
requires pppIface(interface) && pppQueues(interface->pppContext) && \initialized(&interface->pppContext->txBuffer[interface->pppContext->txReadIndex]) && \valid(c);
requires \separated(c, interface, interface->pppContext);
terminates \true; exits \false;
assigns *c, interface->pppContext->txReadIndex, interface->pppContext->txBufferLen, interface->nicTxEvent;
ensures idx: pppIdx(interface->pppContext);
ensures ini: pppIni(interface->pppContext);
ensures \initialized(c);
@@ contract pppHdlcDriverWriteRxQueue
requires pppIface(interface) && pppQueues(interface->pppContext) && \initialized(&interface->netContext) && \valid(interface->netContext);
requires \separated(interface->netContext, interface, interface->pppContext);
terminates \true; exits \false;
assigns interface->pppContext->rxBuffer[0..PPP_RX_BUFFER_SIZE-1], interface->pppContext->rxWriteIndex, interface->pppContext->rxBufferLen, interface->pppContext->rxFrameCount, interface->nicEvent, interface->netContext->event;
ensures idx: pppIdx(interface->pppContext);
ensures ini: pppIni(interface->pppContext);
