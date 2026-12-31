#include "core/net.h"
#include "ntp/ntp_debug.h"

void timestampZero(void) { NtpTimestamp t = {0, 0}; ntpDumpTimestamp(&t); }
void timestampDistinct(void) { NtpTimestamp t = {HTONL(0x01020304), HTONL(0xFEDCBA98)}; ntpDumpTimestamp(&t); }
void timestampAll(uint32_t seconds, uint32_t fraction) { NtpTimestamp t; t.seconds = seconds; t.fraction = fraction; ntpDumpTimestamp(&t); }
void timestampReadonly(void) { static const NtpTimestamp t = {HTONL(1), HTONL(0xFFFFFFFF)}; ntpDumpTimestamp(&t); }
void extensionZero(void) { ntpDumpExtension(NULL, 0); }
void extensionThree(void) { ntpDumpExtension(NULL, 3); }
void extensionUnknownEmpty(void) { NtpExtension e; e.fieldType = HTONS(0x9999); ntpDumpExtension(&e, 4); }
void extensionKnownEmpty(void) { NtpExtension e; e.fieldType = HTONS(NTP_EXTENSION_TYPE_UNIQUE_ID); ntpDumpExtension(&e, 4); }
void extensionSparseValue(void) { uint8_t b[6]; b[0] = 0x99; b[1] = 0x99; b[4] = 0xA1; b[5] = 0xB2; ntpDumpExtension((const NtpExtension *)b, 6); }
void extensionReadonlyValue(void) { static const uint8_t b[7] = {0x99, 0x99, 0xFF, 0xFF, 0xA1, 0xB2, 0xC3}; ntpDumpExtension((const NtpExtension *)b, 7); }
void structuralFour(void) { NtpExtension e; e.fieldType = HTONS(NTP_EXTENSION_TYPE_NTS_AEAD); ntpDumpExtension(&e, 4); }
void structuralSeven(void) { uint8_t b[7]; b[0] = 4; b[1] = 4; ntpDumpExtension((const NtpExtension *)b, 7); }
void structuralInvalid(void) { NtpNtsAeadExtension e; e.fieldType = HTONS(NTP_EXTENSION_TYPE_NTS_AEAD); e.nonceLength = HTONS(1); e.ciphertextLength = HTONS(0); ntpDumpExtension((const NtpExtension *)&e, 8); }
void structuralMaxLengths(void) { NtpNtsAeadExtension e; e.fieldType = HTONS(NTP_EXTENSION_TYPE_NTS_AEAD); e.nonceLength = HTONS(65535); e.ciphertextLength = HTONS(65535); ntpDumpExtension((const NtpExtension *)&e, 8); }
void structuralEmpty(void) { NtpNtsAeadExtension e; e.fieldType = HTONS(NTP_EXTENSION_TYPE_NTS_AEAD); e.nonceLength = 0; e.ciphertextLength = 0; ntpDumpExtension((const NtpExtension *)&e, 8); }
void structuralUnusedTail(void) { uint8_t b[16]; b[0] = 4; b[1] = 4; b[4] = 0; b[5] = 1; b[6] = 0; b[7] = 2; b[8] = 0xA1; b[9] = 0xB2; b[10] = 0xC3; ntpDumpExtension((const NtpExtension *)b, sizeof(b)); }
void structuralHugeArgument(void) { NtpNtsAeadExtension e; e.fieldType = HTONS(NTP_EXTENSION_TYPE_NTS_AEAD); e.nonceLength = 0; e.ciphertextLength = 0; ntpDumpExtension((const NtpExtension *)&e, (size_t)-1); }
void callerExtensionsShort(void) { ntpDumpExtensions(NULL, 3); }
void callerExtensionsOne(void) { NtpExtension e; e.fieldType = HTONS(0x9999); e.length = HTONS(4); ntpDumpExtensions((const uint8_t *)&e, 4); }
void callerPacket(void) { NtpHeader h = {0}; ntpDumpPacket(&h, sizeof(h)); }
void missingTimestampObject(void) { ntpDumpTimestamp(NULL); }
void missingTimestampFraction(void) { NtpTimestamp t; t.seconds = 0; ntpDumpTimestamp(&t); }
void missingExtensionObject(void) { ntpDumpExtension(NULL, 4); }
void missingExtensionType(void) { NtpExtension e; ntpDumpExtension(&e, 4); }
void missingValueStorage(void) { NtpExtension e; e.fieldType = HTONS(0x9999); ntpDumpExtension(&e, 5); }
void missingStructuralLengths(void) { NtpNtsAeadExtension e; e.fieldType = HTONS(NTP_EXTENSION_TYPE_NTS_AEAD); ntpDumpExtension((const NtpExtension *)&e, 8); }
void missingStructuralPayload(void) { NtpNtsAeadExtension e; e.fieldType = HTONS(NTP_EXTENSION_TYPE_NTS_AEAD); e.nonceLength = HTONS(1); e.ciphertextLength = 0; ntpDumpExtension((const NtpExtension *)&e, 9); }
void falseShortExtension(void) { ntpDumpExtension(NULL, 3); /*@ assert negative_post: \false; */ }
void falseTimestamp(void) { NtpTimestamp t = {0, 0}; ntpDumpTimestamp(&t); /*@ assert negative_post: \false; */ }
void falseStructuralShort(void) { NtpExtension e; e.fieldType = HTONS(NTP_EXTENSION_TYPE_NTS_AEAD); ntpDumpExtension(&e, 4); /*@ assert negative_post: \false; */ }
