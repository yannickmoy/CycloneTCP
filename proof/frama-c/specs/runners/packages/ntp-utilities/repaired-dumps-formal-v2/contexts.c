#include "core/net.h"
#include "ntp/ntp_debug.h"
#include "sntp/sntp_client_misc.h"

void extensionsZero(void) { ntpDumpExtensions(NULL, 0); }
void extensionsThree(void) { ntpDumpExtensions(NULL, 3); }
void firstZero(void) { NtpExtension e; e.length = HTONS(0); ntpDumpExtensions((const uint8_t *)&e, 4); }
void firstThree(void) { NtpExtension e; e.length = HTONS(3); ntpDumpExtensions((const uint8_t *)&e, 4); }
void firstTooLarge(void) { NtpExtension e; e.length = HTONS(5); ntpDumpExtensions((const uint8_t *)&e, 4); }
void firstMax(void) { NtpExtension e; e.length = HTONS(65535); ntpDumpExtensions((const uint8_t *)&e, 4); }
void emptyValue(void) { NtpExtension e; e.fieldType = HTONS(0x9999); e.length = HTONS(4); ntpDumpExtensions((const uint8_t *)&e, 4); }
void trailingOne(void) { uint8_t b[5] = {0x99, 0x99, 0, 4, 0}; ntpDumpExtensions(b, sizeof(b)); }
void trailingTwo(void) { uint8_t b[6] = {0x99, 0x99, 0, 4, 0, 0}; ntpDumpExtensions(b, sizeof(b)); }
void trailingThree(void) { uint8_t b[7] = {0x99, 0x99, 0, 4, 0, 0, 0}; ntpDumpExtensions(b, sizeof(b)); }
void twoEmptyValues(void) { uint8_t b[8] = {0x99, 0x99, 0, 4, 0x99, 0x99, 0, 4}; ntpDumpExtensions(b, sizeof(b)); }
void secondInvalid(void) { uint8_t b[8]; b[0]=0x99; b[1]=0x99; b[2]=0; b[3]=4; b[6]=0; b[7]=3; ntpDumpExtensions(b, sizeof(b)); }
void valueBytes(void) { const uint8_t b[7] = {0x99, 0x99, 0, 7, 0xA1, 0xB2, 0xC3}; ntpDumpExtensions(b, sizeof(b)); }
void structuralEmpty(void) { const uint8_t b[8] = {4, 4, 0, 8, 0, 0, 0, 0}; ntpDumpExtensions(b, sizeof(b)); }
void packetZero(void) { ntpDumpPacket(NULL, 0); }
void packetShort(void) { ntpDumpPacket(NULL, 47); }
void packetZeroHeader(void) { NtpHeader h = {0}; ntpDumpPacket(&h, sizeof(h)); }
void packetPoll31(void) { NtpHeader h = {0}; h.poll=31; ntpDumpPacket(&h, sizeof(h)); }
void packetPoll32(void) { NtpHeader h = {0}; h.poll=32; ntpDumpPacket(&h, sizeof(h)); }
void packetPoll255(void) { NtpHeader h = {0}; h.poll=255; ntpDumpPacket(&h, sizeof(h)); }
void packetAllPolls(uint8_t value) { NtpHeader h = {0}; h.poll=value; ntpDumpPacket(&h, sizeof(h)); }
void readonlyPacket(void) { static const NtpHeader h = {0}; ntpDumpPacket(&h, sizeof(h)); }
void packetTrailingThree(void) { uint8_t b[51] = {0}; ntpDumpPacket((const NtpHeader *)b, sizeof(b)); }
void callerShort(void) { error_t e=sntpClientCheckResponse(NULL,NULL,0,NULL,47); (void)e; /*@ assert short_error: e == ERROR_INVALID_MESSAGE; */ }
void callerVersionZero(void)
{
   SntpClientContext c;
   c.serverIpAddr.length=sizeof(Ipv4Addr);
   c.serverIpAddr.ipv4Addr=HTONL(0xE0000001);
   c.serverPort=123;
   for(size_t n=0;n<48;n++) c.message[n]=0;
   error_t e=sntpClientCheckResponse(&c,NULL,123,NULL,48);
   (void)e;
   /*@ assert version_error: e == ERROR_INVALID_MESSAGE; */
}
void missingPrefixObject(void) { ntpDumpExtensions(NULL,4); }
void missingPrefixInit(void) { NtpExtension e; ntpDumpExtensions((const uint8_t *)&e,4); }
void missingHeaderObject(void) { ntpDumpPacket(NULL,48); }
void missingHeaderInit(void) { NtpHeader h; ntpDumpPacket(&h,48); }
void missingAppendedStorage(void) { NtpHeader h={0}; ntpDumpPacket(&h,52); }
void falseShortExtensions(void) { ntpDumpExtensions(NULL,3); /*@ assert negative_post: \false; */ }
void falseFirstInvalid(void) { NtpExtension e; e.length=HTONS(3); ntpDumpExtensions((const uint8_t *)&e,4); /*@ assert negative_post: \false; */ }
void falseShortPacket(void) { ntpDumpPacket(NULL,47); /*@ assert negative_post: \false; */ }
void falseActivePacket(void) { NtpHeader h={0}; ntpDumpPacket(&h,sizeof(h)); /*@ assert negative_post: \false; */ }
