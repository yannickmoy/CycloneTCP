/* Functional buffer-readiness interface. Verify against original SDK tls.c.
 * This contains no assumption about cryptographic operations or transport I/O.
 */
#ifndef PROOF_TLS_RX_READY_H
#define PROOF_TLS_RX_READY_H
#include "tls/tls.h"
/*@
#if (DTLS_SUPPORT == DISABLED)
   requires context != \null ==> \valid_read(&context->rxBufferLen);
   requires context != \null ==> \initialized(&context->rxBufferLen);
   terminates \true;
   exits \false;
   behavior absent:
      assumes context == \null;
      assigns \result \from indirect:context;
      ensures \result == FALSE;
   behavior present:
      assumes context != \null;
      assigns \result \from indirect:context, context->rxBufferLen, indirect:context->rxBufferLen;
      ensures \result == (context->rxBufferLen > 0 ? TRUE : FALSE);
   complete behaviors;
   disjoint behaviors;
#else
   terminates \false;
   exits \true;
#endif
*/
bool_t tlsIsRxReady(TlsContext *context);
#endif
