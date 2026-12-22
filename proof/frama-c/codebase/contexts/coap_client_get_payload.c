/* SPDX-License-Identifier: GPL-2.0-or-later */
/* Eva-only packet storage context; see COMPLETION_PASS.md for its scope. */
#include "coap/coap_client_request.c"
#include "__fc_builtin.h"

void proofEvaGeneratedEntry(void)
{
   CoapMessage message = {0};
   Frama_C_make_unknown((char *)message.buffer, sizeof(message.buffer));
   message.length = Frama_C_interval(0, sizeof(message.buffer));
   /*@ assert packet_initialized:
      \initialized(message.buffer + (0 .. message.length-1));
   */
   const uint8_t *payload;
   size_t length;
   (void) coapClientGetPayload(NULL, &payload, &length);
   (void) coapClientGetPayload(&message, NULL, &length);
   (void) coapClientGetPayload(&message, &payload, NULL);
   (void) coapClientGetPayload(&message, &payload, &length);
}
