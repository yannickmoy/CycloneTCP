@@ contract pppSendConfigureAckNak
requires \valid(context) && \initialized(&context->interface);
requires \valid_read((uint8_t *)configureReqPacket + (0 .. 4 - 1)) && \initialized((uint8_t *)configureReqPacket + (0 .. 4 - 1));
requires \valid_read((uint8_t *)configureReqPacket + (0 .. be16(configureReqPacket->length) - 1)) && \initialized((uint8_t *)configureReqPacket + (0 .. be16(configureReqPacket->length) - 1));
requires 4 <= be16(configureReqPacket->length) && optList((uint8_t *)configureReqPacket + 4, be16(configureReqPacket->length) - 4);
requires \separated(context, (uint8_t *)configureReqPacket + (0 .. be16(configureReqPacket->length) - 1));
requires own_storage: \separated(&nbPool[0 .. NET_MEM_POOL_BUFFER_SIZE - 1], &nbCell, &nbContig, context, (uint8_t *)configureReqPacket + (0 .. be16(configureReqPacket->length) - 1));
terminates \true; exits \false;
@@ loop pppSendConfigureAckNak 0
loop invariant 0 <= length <= \at(be16(configureReqPacket->length), Pre) - 4;
loop invariant (uint8_t *)option == (uint8_t *)configureReqPacket + \at(be16(configureReqPacket->length), Pre) - length;
loop invariant optList((uint8_t *)option, length);
loop invariant \initialized((uint8_t *)configureAckNakPacket + (0 .. 3)) && 4 <= configureAckNakPacket->length;
loop invariant configureAckNakPacket->length + length <= \at(be16(configureReqPacket->length), Pre) + (protocol == PPP_PROTOCOL_LCP && answered((uint8_t *)configureAckNakPacket, configureAckNakPacket->length) ? 1 : 0);
loop assigns length, option, context->peerConfig, ((uint8_t *)configureAckNakPacket)[2 .. 3], ((uint8_t *)configureAckNakPacket)[4 .. \at(be16(configureReqPacket->length), Pre)];
loop variant length;
@@ contract pppSendTerminateReq
requires \valid(context) && \initialized(&context->interface);
requires own_storage: \separated(&nbPool[0 .. NET_MEM_POOL_BUFFER_SIZE - 1], &nbCell, &nbContig, context);
terminates \true; exits \false; assigns nbPool[0 .. NET_MEM_POOL_BUFFER_SIZE - 1], nbCell, nbContig;
@@ contract pppSendTerminateAck
requires \valid(context) && \initialized(&context->interface);
requires own_storage: \separated(&nbPool[0 .. NET_MEM_POOL_BUFFER_SIZE - 1], &nbCell, &nbContig, context);
terminates \true; exits \false; assigns nbPool[0 .. NET_MEM_POOL_BUFFER_SIZE - 1], nbCell, nbContig;
@@ contract pppSendCodeRej
requires \valid(context) && \initialized(&context->interface);
requires \initialized(&context->peerConfig.mru);
requires \valid_read((uint8_t *)packet + (0 .. 4 - 1)) && \initialized((uint8_t *)packet + (0 .. 4 - 1));
requires \valid_read((uint8_t *)packet + (0 .. be16(packet->length) - 1)) && \initialized((uint8_t *)packet + (0 .. be16(packet->length) - 1));
requires own_storage: \separated(&nbPool[0 .. NET_MEM_POOL_BUFFER_SIZE - 1], &nbCell, &nbContig, context, (uint8_t *)packet + (0 .. be16(packet->length) - 1));
terminates \true; exits \false; assigns nbPool[0 .. NET_MEM_POOL_BUFFER_SIZE - 1], nbCell, nbContig;
@@ contract pppSendProtocolRej
requires \valid(context) && \initialized(&context->interface);
requires \initialized(&context->peerConfig.mru);
requires length <= 65535;
requires length > 0 ==> \valid_read(information + (0 .. length - 1)) && \initialized(information + (0 .. length - 1));
requires own_storage: \separated(&nbPool[0 .. NET_MEM_POOL_BUFFER_SIZE - 1], &nbCell, &nbContig, context, information + (0 .. length - 1));
terminates \true; exits \false; assigns nbPool[0 .. NET_MEM_POOL_BUFFER_SIZE - 1], nbCell, nbContig;
@@ contract pppSendEchoRep
requires \valid(context) && \initialized(&context->interface);
requires \initialized(&context->peerConfig.mru);
requires \initialized(&context->localConfig.magicNumber);
requires \valid_read((uint8_t *)echoReqPacket + (0 .. 4 - 1)) && \initialized((uint8_t *)echoReqPacket + (0 .. 4 - 1));
requires \valid_read((uint8_t *)echoReqPacket + (0 .. be16(echoReqPacket->length) - 1)) && \initialized((uint8_t *)echoReqPacket + (0 .. be16(echoReqPacket->length) - 1));
requires own_storage: \separated(&nbPool[0 .. NET_MEM_POOL_BUFFER_SIZE - 1], &nbCell, &nbContig, context, (uint8_t *)echoReqPacket + (0 .. be16(echoReqPacket->length) - 1));
terminates \true; exits \false; assigns nbPool[0 .. NET_MEM_POOL_BUFFER_SIZE - 1], nbCell, nbContig;
@@ contract pppAddOption
requires \valid((uint8_t *)packet + (0 .. 3)) && \initialized((uint8_t *)packet + (0 .. 3)) && 4 <= packet->length;
requires room: optionLen <= 253 ==> packet->length + optionLen + 2 <= 65535 && \valid((uint8_t *)packet + (0 .. packet->length + optionLen + 1));
requires optionLen > 0 ==> \valid_read((uint8_t *)optionValue + (0 .. optionLen - 1)) && \initialized((uint8_t *)optionValue + (0 .. optionLen - 1));
requires \separated((uint8_t *)packet + (0 .. packet->length + optionLen + 1), (uint8_t *)optionValue + (0 .. optionLen - 1));
terminates \true; exits \false; assigns packet->length, ((uint8_t *)packet)[packet->length .. packet->length + optionLen + 1];
ensures \result == NO_ERROR ==> packet->length == \old(packet->length) + optionLen + 2;
