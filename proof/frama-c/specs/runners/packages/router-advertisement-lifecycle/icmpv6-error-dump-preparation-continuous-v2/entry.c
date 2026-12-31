#include "core/net.h"
#include "ipv6/icmpv6.h"
void dumpDestFields(void) { Icmpv6DestUnreachableMessage m; m.type=1; m.code=7; m.checksum=HTONS(0x1234); icmpv6DumpDestUnreachableMessage(&m); }
void dumpBigFields(void) { Icmpv6PacketTooBigMessage m; m.type=2; m.code=0; m.checksum=HTONS(0xABCD); m.mtu=HTONL(0x01020304); icmpv6DumpPacketTooBigMessage(&m); }
void dumpDestReadonly(void) { const Icmpv6DestUnreachableMessage m={1,7,HTONS(0x1234),0}; icmpv6DumpDestUnreachableMessage(&m); }
void helperSuspendResume(void) { osSuspendAllTasks(); osResumeAllTasks(); }
void helperSwap16(void) { (void)swapInt16(0x1234); }
void helperSwap32(void) { (void)swapInt32(0x01020304); }
/*@ ensures false_control: \false; */
void falseDumpDest(void) { dumpDestFields(); }
/*@ ensures false_control: \false; */
void falseDumpBig(void) { dumpBigFields(); }
void negativeDumpDestPointer(void) { icmpv6DumpDestUnreachableMessage(NULL); }
void negativeDumpDestType(void) { Icmpv6DestUnreachableMessage m; m.code=7; m.checksum=HTONS(0x1234); icmpv6DumpDestUnreachableMessage(&m); }
void negativeDumpDestCode(void) { Icmpv6DestUnreachableMessage m; m.type=1; m.checksum=HTONS(0x1234); icmpv6DumpDestUnreachableMessage(&m); }
void negativeDumpDestChecksum(void) { Icmpv6DestUnreachableMessage m; m.type=1; m.code=7; icmpv6DumpDestUnreachableMessage(&m); }
void negativeDumpBigPointer(void) { icmpv6DumpPacketTooBigMessage(NULL); }
void negativeDumpBigMtu(void) { Icmpv6PacketTooBigMessage m; m.type=2; m.code=0; m.checksum=HTONS(0xABCD); icmpv6DumpPacketTooBigMessage(&m); }
