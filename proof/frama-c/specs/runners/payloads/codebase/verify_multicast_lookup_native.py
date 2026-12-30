"""Original dual-stack multicast lookup checks with four active group/source slots."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/socket_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(SOCKET_MAX_MULTICAST_GROUPS==4 && SOCKET_MAX_MULTICAST_SOURCES==4 && IPV4_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED,"Four active dual-stack group/source slots");
static Socket sock,old_sock;static SocketMulticastGroup group,old_group;static IpAddr query,old_query;static unsigned long source_calls,group_calls,source_hits,group_hits,alias_cases;
static int equal(const IpAddr *a,const IpAddr *b){
 if(a->length!=b->length)return 0;
 if(a->length==0)return 1;
 if(a->length==4)return a->ipv4Addr==b->ipv4Addr;
 if(a->length==16){for(unsigned j=0;j<16;j++)if(a->ipv6Addr.b[j]!=b->ipv6Addr.b[j])return 0;return 1;}
 return 0;
}
static void address(IpAddr *a,size_t length,unsigned seed){
 memset(a,(seed+17)&255,sizeof *a);a->length=length;
 if(length==4)a->ipv4Addr=seed*65537U;
 if(length==16)for(unsigned j=0;j<16;j++)a->ipv6Addr.b[j]=(uint8_t)(seed+(seed>>8)*j+j*j);
}
static size_t length(unsigned seed,unsigned mode,unsigned index){
 switch(mode){
 case 0:return (size_t)seed*65537U+(SIZE_MAX/UINT32_MAX)*(index&1);
 case 1:return 0;
 case 2:return 4;
 case 3:return 16;
 default:{const size_t lens[]={0,4,16,5,SIZE_MAX};return lens[(seed+index)%5];}
 }
}
static void check(unsigned seed,unsigned mode){
 memset(&sock,(seed+3)&255,sizeof sock);memset(&group,(seed+5)&255,sizeof group);
 group.numSources=seed%5;
 for(unsigned j=0;j<4;j++){address(&group.sources[j],length(seed,mode,j),seed+j);address(&sock.multicastGroups[j].addr,length(seed,mode,j),seed+j);}
 if(seed&1){group.sources[2]=group.sources[0];sock.multicastGroups[2].addr=sock.multicastGroups[0].addr;}
 address(&query,length(seed,mode,seed%4),seed+(seed%4));
 const IpAddr *q=&query;
 if(mode==6){q=&group.sources[seed%4];alias_cases++;}
 if(mode==7){q=&sock.multicastGroups[seed%4].addr;alias_cases++;}
 int expected=-1;for(unsigned j=0;j<group.numSources;j++)if(equal(&group.sources[j],q)){expected=(int)j;break;}
 SocketMulticastGroup *expected_group=NULL;for(unsigned j=0;j<4;j++)if(equal(&sock.multicastGroups[j].addr,q)){expected_group=&sock.multicastGroups[j];break;}
 memcpy(&old_sock,&sock,sizeof sock);memcpy(&old_group,&group,sizeof group);memcpy(&old_query,&query,sizeof query);
 int actual=socketFindMulticastSrcAddr(&group,q);source_calls++;source_hits+=actual>=0;assert(actual==expected);assert(actual==-1 || (actual>=0 && (unsigned)actual<group.numSources));
 SocketMulticastGroup *found=socketFindMulticastGroupEntry(&sock,q);group_calls++;group_hits+=found!=NULL;assert(found==expected_group);
 assert(!memcmp(&sock,&old_sock,sizeof sock));assert(!memcmp(&group,&old_group,sizeof group));assert(!memcmp(&query,&old_query,sizeof query));
}
int main(void){
 for(unsigned seed=0;seed<65536;seed++)for(unsigned mode=0;mode<8;mode++)check(seed,mode);
 SocketMulticastGroup partial;partial.numSources=0;assert(socketFindMulticastSrcAddr(&partial,NULL)==-1);source_calls++;
 IpAddr empty;empty.length=0;partial.numSources=4;for(unsigned j=0;j<4;j++)partial.sources[j].length=0;
 assert(socketFindMulticastSrcAddr(&partial,&empty)==0);source_calls++;
 Socket partial_socket;for(unsigned j=0;j<4;j++)partial_socket.multicastGroups[j].addr.length=0;
 assert(socketFindMulticastGroupEntry(&partial_socket,&empty)==&partial_socket.multicastGroups[0]);group_calls++;
 static const IpAddr readonly_query={.length=4,.ipv4Addr=UINT32_MAX};
 assert(socketFindMulticastSrcAddr(&partial,&readonly_query)==-1);source_calls++;
 assert(socketFindMulticastGroupEntry(&partial_socket,&readonly_query)==NULL);group_calls++;
 printf("source_calls=%lu; group_calls=%lu; source_hits=%lu; group_hits=%lu; alias_cases=%lu; original bodies, exact earliest matches, full frames, dual-stack and partial inputs passed\n",source_calls,group_calls,source_hits,group_hits,alias_cases);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-DSOCKET_MAX_MULTICAST_GROUPS=4','core/socket_misc.c','core/ip.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(source_calls|group_calls|source_hits|group_hits|alias_cases)=(\d+);',text)};assert len(counts)==5;v.write_json(w/'result.json',{**counts,'original_sources':True,'omitted_definitions':[],'traps':[]});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
