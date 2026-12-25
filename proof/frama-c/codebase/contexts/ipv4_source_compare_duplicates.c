#include "ipv4/ipv4_multicast.c"
#include <stdio.h>
int main(void) {
 Ipv4SrcAddrList a = {.numSources = 2, .sources = {1,1}};
 Ipv4SrcAddrList b = {.numSources = 2, .sources = {1,2}};
 bool_t forward = ipv4CompareSrcAddrLists(&a, &b);
 bool_t reverse = ipv4CompareSrcAddrLists(&b, &a);
 printf("[1,1] vs [1,2]: %d; reverse: %d\n", forward, reverse);
 return forward == TRUE && reverse == FALSE ? 0 : 1;
}
