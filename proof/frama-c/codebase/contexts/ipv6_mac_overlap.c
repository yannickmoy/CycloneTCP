#include "ipv6/ipv6_multicast.c"
#include <stdio.h>
int main(void) {
 Ipv6Addr ip; MacAddr mac;
 ip.b[0]=255; ip.b[12]=1; ip.b[13]=2; ip.b[14]=3; ip.b[15]=4;
 if(ipv6MapMulticastAddrToMac(&ip,&mac)!=NO_ERROR || mac.b[0]!=51 || mac.b[1]!=51 || mac.b[2]!=1 || mac.b[3]!=2 || mac.b[4]!=3 || mac.b[5]!=4) return 1;
 union { Ipv6Addr ip; struct { uint8_t pad[12]; MacAddr mac; } out; } overlap;
 overlap.ip.b[0]=255; overlap.ip.b[12]=1; overlap.ip.b[13]=2; overlap.ip.b[14]=3; overlap.ip.b[15]=4;
 if(ipv6MapMulticastAddrToMac(&overlap.ip,&overlap.out.mac)!=NO_ERROR) return 2;
 for(unsigned i=0;i<6;i++) if(overlap.out.mac.b[i]!=51) return 3;
 ip.b[0]=0;
 if(ipv6MapMulticastAddrToMac(&ip,NULL)!=ERROR_INVALID_ADDRESS) return 4;
 printf("separate output: 33:33:01:02:03:04; offset-12 overlap: 33:33:33:33:33:33; invalid/null returns error\n");
 return 0;
}
