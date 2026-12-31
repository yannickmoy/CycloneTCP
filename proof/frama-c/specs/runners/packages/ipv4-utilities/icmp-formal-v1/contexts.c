#include "core/net.h"
#include "ipv4/icmp.h"
void echoZero(void){IcmpEchoMessage x={0};icmpDumpEchoMessage(&x);}
void echoMax(void){IcmpEchoMessage x={.type=255,.code=255,.checksum=65535,.identifier=65535,.sequenceNumber=65535};icmpDumpEchoMessage(&x);}
void echoReadonly(void){static const IcmpEchoMessage x={.type=8,.code=0,.checksum=HTONS(0x1234),.identifier=HTONS(0x5678),.sequenceNumber=HTONS(0x9ABC)};icmpDumpEchoMessage(&x);}
void echoUnusedTail(void){uint8_t b[16];for(unsigned i=0;i<8;i++)b[i]=0;icmpDumpEchoMessage((const IcmpEchoMessage*)b);}
void missingEchoNull(void){icmpDumpEchoMessage(NULL);}
void missingEchoChecksum(void){IcmpEchoMessage x;x.type=0;x.code=0;x.identifier=0;x.sequenceNumber=0;icmpDumpEchoMessage(&x);}
void missingEchoSequence(void){IcmpEchoMessage x;x.type=0;x.code=0;x.checksum=0;x.identifier=0;icmpDumpEchoMessage(&x);}
void falseEcho(void){IcmpEchoMessage x={0};icmpDumpEchoMessage(&x);/*@ assert negative_post: \false; */}
void errorSparse(void){IcmpErrorMessage x;x.type=3;x.code=1;x.checksum=HTONS(0x1234);x.parameter=7;icmpDumpErrorMessage(&x);}
void errorMax(void){IcmpErrorMessage x;x.type=255;x.code=255;x.checksum=65535;x.parameter=255;icmpDumpErrorMessage(&x);}
void errorReadonly(void){static const IcmpErrorMessage x={.type=12,.code=0,.checksum=HTONS(0x1234),.parameter=7};icmpDumpErrorMessage(&x);}
void errorUnusedTail(void){uint8_t b[16];for(unsigned i=0;i<5;i++)b[i]=0;icmpDumpErrorMessage((const IcmpErrorMessage*)b);}
void errorFiveBytes(void){uint8_t b[5]={3,1,0x12,0x34,7};icmpDumpErrorMessage((const IcmpErrorMessage*)b);}
void missingErrorNull(void){icmpDumpErrorMessage(NULL);}
void missingErrorChecksum(void){IcmpErrorMessage x;x.type=0;x.code=0;x.parameter=0;icmpDumpErrorMessage(&x);}
void missingErrorParameter(void){IcmpErrorMessage x;x.type=0;x.code=0;x.checksum=0;icmpDumpErrorMessage(&x);}
void falseError(void){IcmpErrorMessage x;x.type=0;x.code=0;x.checksum=0;x.parameter=0;icmpDumpErrorMessage(&x);/*@ assert negative_post: \false; */}
unsigned schedulerMarker;
void schedulerFrame(void){schedulerMarker=7;osSuspendAllTasks();osResumeAllTasks();/*@ assert preserved_marker: schedulerMarker == 7; */}
void falseScheduler(void){osSuspendAllTasks();osResumeAllTasks();/*@ assert negative_post: \false; */}
