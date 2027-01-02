@@ contract smtpClientSendData
requires \valid(context) && \initialized(&context->socket) && \initialized(&context->tlsContext) && context->socket == &proofSocket && (context->tlsContext == \null || context->tlsContext == &proofTls);
requires length > 0 ==> \valid_read((char *)data + (0 .. length - 1)); requires written == \null || \valid(written);
terminates \true; exits \false; assigns *written;
@@ contract smtpClientReceiveData
requires \valid(context) && \initialized(&context->socket) && \initialized(&context->tlsContext) && context->socket == &proofSocket && (context->tlsContext == \null || context->tlsContext == &proofTls);
requires size > 0 ==> \valid((char *)data + (0 .. size - 1)); requires received == \null || \valid(received);
terminates \true; exits \false; assigns *received, ((char *)data)[0 .. size - 1];
