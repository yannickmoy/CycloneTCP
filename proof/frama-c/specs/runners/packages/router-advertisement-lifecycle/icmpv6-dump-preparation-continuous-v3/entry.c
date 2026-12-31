#include "core/net.h"
#include "ipv6/icmpv6.h"
void dumpMessageFields(void) { Icmpv6Header m; m.type=128; m.code=7; m.checksum=HTONS(0x1234); icmpv6DumpMessage(&m); }
void dumpEchoFields(void) { Icmpv6EchoMessage m; m.type=129; m.code=0; m.checksum=HTONS(0xABCD); m.identifier=HTONS(0x0102); m.sequenceNumber=HTONS(0xFEDC); icmpv6DumpEchoMessage(&m); }
void dumpMessageReadonly(void) { const Icmpv6Header m={128,7,HTONS(0x1234)}; icmpv6DumpMessage(&m); }
void helperSuspendResume(void) { osSuspendAllTasks(); osResumeAllTasks(); }
void helperSwap16(void) { (void)swapInt16(0x1234); }
/*@ ensures false_control: \false; */
void falseDumpMessage(void) { dumpMessageFields(); }
/*@ ensures false_control: \false; */
void falseDumpEcho(void) { dumpEchoFields(); }
void negativeDumpMessagePointer(void) { icmpv6DumpMessage(NULL); }
void negativeDumpMessageType(void) { Icmpv6Header m; m.code=7; m.checksum=HTONS(0x1234); icmpv6DumpMessage(&m); }
void negativeDumpMessageCode(void) { Icmpv6Header m; m.type=128; m.checksum=HTONS(0x1234); icmpv6DumpMessage(&m); }
void negativeDumpMessageChecksum(void) { Icmpv6Header m; m.type=128; m.code=7; icmpv6DumpMessage(&m); }
void negativeDumpEchoPointer(void) { icmpv6DumpEchoMessage(NULL); }
void negativeDumpEchoIdentifier(void) { Icmpv6EchoMessage m; m.type=129; m.code=0; m.checksum=HTONS(0xABCD); m.sequenceNumber=HTONS(0xFEDC); icmpv6DumpEchoMessage(&m); }
void negativeDumpEchoSequence(void) { Icmpv6EchoMessage m; m.type=129; m.code=0; m.checksum=HTONS(0xABCD); m.identifier=HTONS(0x0102); icmpv6DumpEchoMessage(&m); }
