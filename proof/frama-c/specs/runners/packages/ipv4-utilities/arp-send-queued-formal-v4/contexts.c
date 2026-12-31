#include <stdint.h>
#include "core/net.h"
#include "core/net_mem.h"
#include "core/nic.h"
#include "ipv4/arp_cache.h"
#include "ipv4/ipv4_misc.h"
static NetInterface send_fixture_iface;
static NetContext send_fixture_context;
static ArpCacheEntry send_fixture_entry;
static void setup(void){send_fixture_iface.netContext=&send_fixture_context;send_fixture_context.interfaces=&send_fixture_iface;send_fixture_context.numInterfaces=1;send_fixture_iface.parent=NULL;send_fixture_iface.nicDriver=NULL;send_fixture_iface.switchDriver=NULL;send_fixture_iface.configured=FALSE;send_fixture_iface.macAddr.b[0]=2;send_fixture_entry.state=ARP_STATE_INCOMPLETE;send_fixture_entry.ipAddr=IPV4_ADDR(10,0,0,1);send_fixture_entry.macAddr.b[0]=2;}
void inactiveNone(void){ArpCacheEntry e;e.state=ARP_STATE_NONE;arpSendQueuedPackets(NULL,&e);
 /*@ assert inactive_zero: e.queueSize==0; */
 /*@ assert inactive_preserved: e.state==ARP_STATE_NONE; */
}
void inactiveStale(void){ArpCacheEntry e;e.state=ARP_STATE_STALE;arpSendQueuedPackets(NULL,&e);
 /*@ assert stale_zero: e.queueSize==0; */
}
void inactiveUnknown(void){ArpCacheEntry e;e.state=(ArpState)77;arpSendQueuedPackets(NULL,&e);
 /*@ assert unknown_zero: e.queueSize==0; */
 /*@ assert unknown_preserved: e.state==77; */
}
void emptyQueue(void){ArpCacheEntry e;e.state=ARP_STATE_INCOMPLETE;e.queueSize=0;arpSendQueuedPackets(NULL,&e);
 /*@ assert empty_zero: e.queueSize==0; */
}
static void packet(size_t offset,unsigned int count,Ipv4Addr dest,unsigned int tags){setup();send_fixture_entry.ipAddr=dest;send_fixture_iface.vlanId=tags?7:0;send_fixture_iface.vmanId=tags?9:0;send_fixture_entry.queueSize=0;for(unsigned int k=0;k<count;k++){NetBuffer *b=netBufferAlloc(64);if(b==NULL){arpSendQueuedPackets(&send_fixture_iface,&send_fixture_entry);return;}send_fixture_entry.queue[k].buffer=b;send_fixture_entry.queue[k].offset=offset;send_fixture_entry.queueSize++;}arpSendQueuedPackets(&send_fixture_iface,&send_fixture_entry);
 /*@ assert pending_zero: send_fixture_entry.queueSize==0; */
}
void actualShort(void){packet(0,1,IPV4_ADDR(10,0,0,1),0);}
void actualHeader(void){packet(14,1,IPV4_ADDR(10,0,0,1),0);}
void actualTwo(void){packet(14,2,IPV4_ADDR(255,255,255,255),0);}
void actualMulticast(void){packet(14,1,IPV4_ADDR(224,0,0,1),0);}
void actualTagged(void){packet(22,1,IPV4_ADDR(10,0,0,1),1);}
void helperStats(void){setup();ipv4UpdateOutStats(&send_fixture_iface,IPV4_ADDR(224,0,0,1),3);
 /*@ assert stats_octets: send_fixture_iface.ipv4IfStats.outOctets==3; */
}
void helperNic(void){setup();error_t r=nicSendPacket(&send_fixture_iface,NULL,0,NULL);(void)r;
 /*@ assert nic_error: r==ERROR_INVALID_INTERFACE; */
}
/*@ ensures negative_post: \false; */
void falseInactive(void){inactiveNone();}
/*@ ensures negative_post: \false; */
void falseEmpty(void){emptyQueue();}
/*@ ensures negative_post: \false; */
void falsePending(void){actualHeader();}
void nullEntry(void){arpSendQueuedPackets(NULL,NULL);}
void tinyEntry(void){unsigned char one;arpSendQueuedPackets(NULL,(ArpCacheEntry*)&one);}
void missingState(void){ArpCacheEntry e;arpSendQueuedPackets(NULL,&e);}
void missingCount(void){ArpCacheEntry e;e.state=ARP_STATE_INCOMPLETE;arpSendQueuedPackets(NULL,&e);}
void missingBuffer(void){ArpCacheEntry e;e.state=ARP_STATE_INCOMPLETE;e.queueSize=1;arpSendQueuedPackets(NULL,&e);}
void missingOffset(void){setup();ArpCacheEntry e;e.state=ARP_STATE_INCOMPLETE;e.queueSize=1;e.queue[0].buffer=netBufferAlloc(64);if(e.queue[0].buffer==NULL)return;arpSendQueuedPackets(&send_fixture_iface,&e);}
void readonlyEntry(void){static const ArpCacheEntry e={.state=ARP_STATE_NONE};arpSendQueuedPackets(NULL,(ArpCacheEntry*)&e);}
void nullInterfacePending(void){ArpCacheEntry e={0};e.state=ARP_STATE_INCOMPLETE;e.queueSize=1;e.queue[0].buffer=netBufferAlloc(64);if(e.queue[0].buffer==NULL)return;arpSendQueuedPackets(NULL,&e);}
void callerAddEmpty(void){setup();const MacAddr mac={.b={2,3,4,5,6,7}};send_fixture_iface.arpCache[0].state=ARP_STATE_INCOMPLETE;send_fixture_iface.arpCache[0].ipAddr=17;send_fixture_iface.arpCache[0].queueSize=0;error_t r=arpAddStaticEntry(&send_fixture_iface,17,&mac);(void)r;
 /*@ assert caller_success: r==NO_ERROR; */
 /*@ assert caller_permanent: send_fixture_iface.arpCache[0].state==ARP_STATE_PERMANENT; */
 /*@ assert caller_empty: send_fixture_iface.arpCache[0].queueSize==0; */
}
