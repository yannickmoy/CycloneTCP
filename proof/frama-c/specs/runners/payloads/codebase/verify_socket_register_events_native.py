"""Original socket registration and all event/lock helpers with complete frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/socket_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(TCP_SUPPORT==ENABLED && UDP_SUPPORT==ENABLED && RAW_SOCKET_SUPPORT==ENABLED,"All transports enabled");
static Socket sock,expected;static NetInterface iface,iface_before;static NetContext context,context_before;static SocketQueueItem queue,queue_before;static TcpSynQueueItem syn,syn_before;static OsEvent oldEvent,newEvent;static unsigned long registered,nulls;
static void check(uint32_t seed,uint32_t type,unsigned oldPresent,unsigned variant){
 uint32_t bits=seed*65537U;memset(&sock,(bits+17)&255,sizeof sock);memset(&iface,(bits+11)&255,sizeof iface);memset(&queue,(bits+7)&255,sizeof queue);memset(&syn,(bits+3)&255,sizeof syn);
 int supported=type==SOCKET_TYPE_STREAM||type==SOCKET_TYPE_DGRAM||type==SOCKET_TYPE_RAW_IP||type==SOCKET_TYPE_RAW_ETH;
 sock.type=type;sock.netContext=&context;oldEvent=~bits;newEvent=bits;sock.userEvent=oldPresent?&oldEvent:NULL;sock.eventMask=supported&&oldPresent?0:(bits^(bits<<7));uint_t mask=supported?0:(bits|(bits>>9));
 if(supported){sock.interface=seed&1?&iface:NULL;iface.linkState=(int32_t)bits;sock.receiveQueue=seed&2?&queue:NULL;sock.synQueue=seed&4?&syn:NULL;sock.state=seed&1?(TcpState)(seed%12):(TcpState)bits;sock.sndUser=bits;sock.sndNxt=~bits;sock.sndUna=bits^0x80000000U;sock.txBufferSize=seed&1?SIZE_MAX:(size_t)bits;sock.rcvUser=~bits;}
 OsEvent *event=variant%3==0?NULL:(variant%3==1?&newEvent:&sock.event);
 memcpy(&expected,&sock,sizeof sock);memcpy(&iface_before,&iface,sizeof iface);memcpy(&queue_before,&queue,sizeof queue);memcpy(&syn_before,&syn,sizeof syn);
 expected.eventMask=oldPresent?(sock.eventMask|mask):mask;expected.userEvent=event;if(supported)expected.eventFlags=0;
 socketRegisterEvents(&sock,event,mask);registered++;assert(!memcmp(&sock,&expected,sizeof sock));assert(!memcmp(&iface,&iface_before,sizeof iface));assert(!memcmp(&queue,&queue_before,sizeof queue));assert(!memcmp(&syn,&syn_before,sizeof syn));assert(!memcmp(&context,&context_before,sizeof context));assert(oldEvent==~bits&&newEvent==bits);
 socketRegisterEvents(NULL,event,~mask);nulls++;
}
static NetContext embedded,embedded_expected;
static void check_embedded(uint32_t seed){
 memset(&embedded,seed&255,sizeof embedded);unsigned index=seed%SOCKET_MAX_COUNT;Socket *p=&embedded.socketTable[index];p->type=seed%5;p->netContext=&embedded;p->interface=NULL;p->receiveQueue=NULL;p->synQueue=NULL;p->state=(TcpState)(seed%12);p->sndUser=seed;p->sndNxt=~seed;p->sndUna=seed*65537U;p->txBufferSize=SIZE_MAX;p->rcvUser=~seed;p->userEvent=seed&1?&oldEvent:NULL;p->eventMask=p->type?0:seed*65537U;uint_t mask=p->type?0:~seed;
 memcpy(&embedded_expected,&embedded,sizeof embedded);Socket *q=&embedded_expected.socketTable[index];q->eventMask=p->userEvent?(p->eventMask|mask):mask;q->userEvent=&p->event;if(p->type)q->eventFlags=0;
 socketRegisterEvents(p,&p->event,mask);registered++;assert(!memcmp(&embedded,&embedded_expected,sizeof embedded));
}
int main(void){
 memset(&context,0xA5,sizeof context);memcpy(&context_before,&context,sizeof context);
 for(uint32_t seed=0;seed<65536;seed++)for(unsigned variant=0;variant<6;variant++)for(unsigned oldPresent=0;oldPresent<2;oldPresent++)check(seed,variant<5?variant:(0x80000000U|seed),oldPresent,variant);
 for(uint32_t seed=0;seed<65536;seed++)check_embedded(seed);
 static const NetContext readonly={0};Socket partial;OsEvent unwritten;partial.type=UINT32_MAX;partial.netContext=(NetContext*)&readonly;partial.userEvent=NULL;socketRegisterEvents(&partial,&unwritten,UINT32_MAX);registered++;assert(partial.eventMask==UINT32_MAX&&partial.userEvent==&unwritten);
 NetContext no_mutex;Socket tcp;tcp.type=SOCKET_TYPE_STREAM;tcp.state=TCP_STATE_CLOSED;tcp.netContext=&no_mutex;tcp.interface=NULL;tcp.userEvent=NULL;socketRegisterEvents(&tcp,NULL,0);registered++;assert(tcp.eventMask==0&&tcp.eventFlags==0&&tcp.userEvent==NULL);
 printf("register_calls=%lu; null_calls=%lu; embedded_calls=65536; original bodies, full frames, fulluint32 states/masks/types, opaque events and readonly/partial contexts passed\n",registered,nulls);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/socket_misc.c','core/net.c','core/tcp_misc.c','core/udp.c','core/raw_socket.c','../Common/os_port_none.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(register_calls|null_calls|embedded_calls)=(\d+);',text)};assert len(counts)==3;v.write_json(w/'result.json',{**counts,'original_sources':True,'omitted_definitions':[],'traps':[]});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
