#include "core/net.h"
#include "ipv6/ipv6.h"
void textExplicit(void) {
 Ipv6Addr address= {.w={0}}; char text[40];
 address.w[0]=HTONS(0x2001); address.w[1]=HTONS(0x0db8); address.w[7]=HTONS(1);
 (void)ipv6AddrToString(&address,text);
}
void textStaticZero(void) { const Ipv6Addr address= {.w={0}}; (void)ipv6AddrToString(&address,NULL); }
void dumpIpv6Header(void) {
 Ipv6Header header={0}; header.version=6; header.trafficClassH=0xa; header.trafficClassL=0xb;
 header.flowLabelH=0xc; header.flowLabelL=HTONS(0x1234); header.payloadLen=HTONS(0x0102); header.nextHeader=17; header.hopLimit=64;
 header.srcAddr.w[0]=HTONS(0x2001); header.srcAddr.w[1]=HTONS(0xdb8); header.srcAddr.w[7]=HTONS(1); header.destAddr.w[7]=HTONS(1);
 ipv6DumpHeader(&header);
}
void helperSuspendResume(void) { osSuspendAllTasks(); osResumeAllTasks(); }
void helperSwap16(void) { (void)swapInt16(0x1234); }
/*@ ensures false_control: \false; */
void falseText(void) { textStaticZero(); }
/*@ ensures false_control: \false; */
void falseHeader(void) { dumpIpv6Header(); }
void negativeTextPointer(void) { char text[40]; (void)ipv6AddrToString(NULL,text); }
void negativeTextWords(void) { Ipv6Addr address; char text[40]; (void)ipv6AddrToString(&address,text); }
void negativeTextOutput(void) { const Ipv6Addr address= {.w={0}}; char short_text[3]; (void)ipv6AddrToString(&address,short_text); }
void negativeHeaderPointer(void) { ipv6DumpHeader(NULL); }
void negativeHeaderInitialization(void) { Ipv6Header header; ipv6DumpHeader(&header); }
