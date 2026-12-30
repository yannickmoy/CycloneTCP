#include <stdlib.h>
#include "core/net.h"
#include "core/ip.h"
#include "core/tcp_misc.h"
#include "core/raw_socket.h"
#include "tftp/tftp_client_misc.h"
/* Every excluded backend aborts. None supplies success or a continuing frame. */
const IpAddr IP_ADDR_UNSPECIFIED = {0};
void ipUpdateMulticastFilter(NetContext *n,NetInterface *i,const IpAddr *a){(void)n;(void)i;(void)a;abort();}
error_t tcpAbort(Socket *s){(void)s;abort();}
void netBufferFree(NetBuffer *b){(void)b;abort();}
size_t netBufferRead(void *d,const NetBuffer *s,size_t o,size_t n){(void)d;(void)s;(void)o;(void)n;abort();}
uint16_t tcpGetDynamicPort(NetContext *n){(void)n;abort();}
void tcpChangeState(Socket *s,TcpState state){(void)s;(void)state;abort();}
void tcpDeleteControlBlock(Socket *s){(void)s;abort();}
error_t tcpReceive(Socket *s,uint8_t *d,size_t n,size_t *r,uint_t f){(void)s;(void)d;(void)n;(void)r;(void)f;abort();}
error_t rawSocketReceiveIpPacket(Socket *s,SocketMsg *m,uint_t f){(void)s;(void)m;(void)f;abort();}
error_t rawSocketReceiveEthPacket(Socket *s,SocketMsg *m,uint_t f){(void)s;(void)m;(void)f;abort();}
void tftpClientProcessPacket(TftpClientContext *c,const IpAddr *a,uint16_t p){(void)c;(void)a;(void)p;abort();}
error_t tftpClientRetransmitPacket(TftpClientContext *c){(void)c;abort();}
error_t tcpSend(Socket *s,const uint8_t *d,size_t n,size_t *w,uint_t f){(void)s;(void)d;(void)n;(void)w;(void)f;abort();}
error_t udpSendDatagram(Socket *s,const SocketMsg *m,uint_t f){(void)s;(void)m;(void)f;abort();}
error_t rawSocketSendIpPacket(Socket *s,const SocketMsg *m,uint_t f){(void)s;(void)m;(void)f;abort();}
error_t rawSocketSendEthPacket(Socket *s,const SocketMsg *m,uint_t f){(void)s;(void)m;(void)f;abort();}
