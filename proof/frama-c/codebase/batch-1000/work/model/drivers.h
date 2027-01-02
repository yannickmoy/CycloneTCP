/* Boundary of the MAC drivers: PHY/switch callbacks, packet delivery, buffer copies, delays. Assumed: they return and leave the
   driver's own (static) state alone. Registers are volatile cells of the peripheral address range: any read value is possible. */
#include "core/net.h"
#include "os.h"
/*@ terminates \true; exits \false; assigns interface->linkState, \result \from \nothing; */ error_t proofPhyInit(NetInterface *interface);
/*@ terminates \true; exits \false; assigns interface->linkState \from \nothing; */ void proofPhyVoid(NetInterface *interface);
/*@ terminates \true; exits \false; assigns \result \from \nothing; */ error_t proofTag(NetInterface *interface, NetBuffer *buffer, size_t *offset, NetTxAncillary *ancillary);
/*@ requires \valid(interface) && \valid(packet+(0..length-1)) && \initialized(packet+(0..length-1)) && \valid(ancillary);
    terminates \true; exits \false; assigns packet[0..length-1] \from packet[0..length-1]; assigns *ancillary \from *ancillary; */
void nicProcessPacket(NetInterface *interface, uint8_t *packet, size_t length, NetRxAncillary *ancillary);
/*@ terminates \true; exits \false; assigns interface->linkState \from \nothing; */ void nicNotifyLinkChange(NetInterface *interface);
/*@ requires \valid_read(src) && srcOffset<=SIZE_MAX-length; requires \valid((uint8_t *)dest+(0..length-1)); terminates \true; exits \false;
    assigns ((uint8_t *)dest)[0..length-1] \from indirect:src, srcOffset; assigns \result \from indirect:src, srcOffset, length; */
size_t netBufferRead(void *dest, const NetBuffer *src, size_t srcOffset, size_t length);
/*@ requires \valid_read(buffer) ; terminates \true; exits \false; assigns \result \from indirect:*buffer; */
size_t netBufferGetLength(const NetBuffer *buffer);
/*@ requires \valid_read(buffer); terminates \true; exits \false; assigns \result \from indirect:*buffer; */
void *netBufferAt(const NetBuffer *buffer, size_t offset, size_t length);
/*@ terminates \true; exits \false; assigns \nothing; */ void usleep_proof(void);
/*@ terminates \true; exits \false; assigns \nothing; */ void sleep_proof(void);
