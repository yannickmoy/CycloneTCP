#include "core/net.h"
#include "ipv6/icmpv6.h"
void dumpErrorFields(void) { Icmpv6ErrorMessage m; m.type=4; m.code=2; m.checksum=HTONS(0x1234); m.parameter=HTONL(0x01020304); icmpv6DumpErrorMessage(&m); }
void dumpErrorReadonly(void) { const Icmpv6ErrorMessage m={4,2,HTONS(0x1234),HTONL(0x01020304)}; icmpv6DumpErrorMessage(&m); }
void helperSuspendResume(void) { osSuspendAllTasks(); osResumeAllTasks(); }
void helperSwap16(void) { (void)swapInt16(0x1234); }
void helperSwap32(void) { (void)swapInt32(0x01020304); }
/*@ ensures false_control: \false; */
void falseDumpError(void) { dumpErrorFields(); }
void negativeDumpErrorPointer(void) { icmpv6DumpErrorMessage(NULL); }
void negativeDumpErrorType(void) { Icmpv6ErrorMessage m; m.code=2; m.checksum=HTONS(0x1234); m.parameter=HTONL(0x01020304); icmpv6DumpErrorMessage(&m); }
void negativeDumpErrorCode(void) { Icmpv6ErrorMessage m; m.type=4; m.checksum=HTONS(0x1234); m.parameter=HTONL(0x01020304); icmpv6DumpErrorMessage(&m); }
void negativeDumpErrorChecksum(void) { Icmpv6ErrorMessage m; m.type=4; m.code=2; m.parameter=HTONL(0x01020304); icmpv6DumpErrorMessage(&m); }
void negativeDumpErrorParameter(void) { Icmpv6ErrorMessage m; m.type=4; m.code=2; m.checksum=HTONS(0x1234); icmpv6DumpErrorMessage(&m); }
