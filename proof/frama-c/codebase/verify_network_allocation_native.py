"""Exercise heap-backed buffer allocation, cleanup and wrapper length arithmetic."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net_mem.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/ethernet.h"
#include "core/ip.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <stddef.h>
#include <string.h>
_Static_assert(NET_MEM_POOL_SUPPORT==DISABLED && NET_MEM_POOL_BUFFER_SIZE==1536 && IPV4_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED && ETH_SUPPORT==ENABLED && ETH_VLAN_SUPPORT==ENABLED && ETH_VMAN_SUPPORT==ENABLED && ETH_PORT_TAGGING_SUPPORT==ENABLED && IPV4_IPSEC_SUPPORT==DISABLED && sizeof(size_t)==8 && sizeof(NetBuffer)==8 && sizeof(ChunkDesc)==16,"Reviewed allocation profile");
enum { expectedChunks=3+(8192+1535)/1536,headerBytes=8+expectedChunks*16,firstCapacity=1536-headerBytes,totalCapacity=firstCapacity+(expectedChunks-1)*1536,ethernetOverhead=14+4+4+ETH_PORT_TAG_SIZE,ipOverhead=48+ethernetOverhead };
_Static_assert(IPV4_MAX_FRAG_DATAGRAM_SIZE==8192 && IPV6_MAX_FRAG_DATAGRAM_SIZE==8192 && expectedChunks==9 && firstCapacity==1384 && totalCapacity==13672 && ethernetOverhead==26 && ipOverhead==74,"Reviewed sizes");
static unsigned long raw_calls,ethernet_calls,ip_calls,successes,capacity_failures,wrapped_successes,frees,pool_calls;
static void shape(NetBuffer *buffer,size_t expectedLength){
 assert(buffer && buffer->maxChunkCount==expectedChunks);size_t wantedCount=expectedLength==0?0:expectedLength<=firstCapacity?1:1+(expectedLength-firstCapacity+1535)/1536;assert(buffer->chunkCount==wantedCount);
 if(!expectedLength){assert(buffer->chunk[0].address==NULL && buffer->chunk[0].length==0 && buffer->chunk[0].size==0);return;}
 size_t remaining=expectedLength;for(unsigned i=0;i<buffer->chunkCount;i++){size_t capacity=i?1536:firstCapacity;size_t n=remaining<capacity?remaining:capacity;assert(buffer->chunk[i].length==n && buffer->chunk[i].size==(i?1536:0));assert(buffer->chunk[i].address);if(!i)assert(buffer->chunk[i].address==(uint8_t*)buffer+headerBytes);else for(unsigned j=0;j<i;j++)assert(buffer->chunk[i].address!=buffer->chunk[j].address);uint8_t *bytes=buffer->chunk[i].address;assert(n>0);bytes[0]=0x12;bytes[n-1]=0x34;assert(bytes[n-1]==0x34);remaining-=n;}assert(!remaining);assert(netBufferGetLength(buffer)==expectedLength);
}
static void check(unsigned kind,size_t length){
 size_t overhead=kind==1?ethernetOverhead:kind==2?ipOverhead:0;size_t requested=length+overhead;int wrapped=length>SIZE_MAX-overhead;
 struct { unsigned char before[16];size_t offset;unsigned char after[16]; } frame,expected;memset(&frame,0xa5,sizeof frame);frame.offset=length^UINT64_C(0x0123456789abcdef);memcpy(&expected,&frame,sizeof frame);NetBuffer *buffer;
 if(kind==0){buffer=netBufferAlloc(length);raw_calls++;}else if(kind==1){buffer=ethAllocBuffer(length,&frame.offset);ethernet_calls++;}else{buffer=ipAllocBuffer(length,&frame.offset);ip_calls++;}
 if(requested>totalCapacity){assert(buffer==NULL);capacity_failures++;}else{assert(buffer);shape(buffer,requested);if(kind)expected.offset=overhead;if(wrapped){assert(kind && requested<overhead && frame.offset>netBufferGetLength(buffer));wrapped_successes++;}else if(kind){assert(netBufferGetLength(buffer)>=frame.offset && netBufferGetLength(buffer)-frame.offset==length);}successes++;netBufferFree(buffer);frees++;}
 assert(!memcmp(&frame,&expected,sizeof frame));
}
int main(void){
 for(size_t length=0;length<65536;length++)for(unsigned kind=0;kind<3;kind++)check(kind,length);
 for(size_t distance=0;distance<=80;distance++)for(unsigned kind=0;kind<3;kind++)check(kind,SIZE_MAX-distance);
 const size_t extra[]={UINT64_C(1)<<32,UINT64_C(1)<<48,UINT64_C(1)<<63,totalCapacity,firstCapacity,firstCapacity+1};for(unsigned k=0;k<sizeof extra/sizeof extra[0];k++)for(unsigned kind=0;kind<3;kind++)check(kind,extra[k]);
 const size_t sizes[]={0,1,7,8,16,31,32,63,64,127,128,255,256,1535,1536,65535};for(unsigned k=0;k<sizeof sizes/sizeof sizes[0];k++){uint8_t *p=memPoolAlloc(sizes[k]);if(sizes[k]){assert(p);p[0]=0x56;p[sizes[k]-1]=0x78;assert(p[sizes[k]-1]==0x78);}memPoolFree(p);pool_calls++;}
 assert(wrapped_successes==100);printf("raw=%lu; ethernet=%lu; ip=%lu; successes=%lu; capacity_failures=%lu; wrapped_successes=%lu; frees=%lu; pool=%lu; original allocation/resize/free/OS bodies, exact descriptors and total length, boundary payload writes, guarded offset frames and leak checks passed; wrapped successes are outside a non-wrapping payload-size contract\n",raw_calls,ethernet_calls,ip_calls,successes,capacity_failures,wrapped_successes,frees,pool_calls);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net_mem.c','core/ethernet.c','core/ip.c',str(r.parent/'Common/os_port_none.c'),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(raw|ethernet|ip|successes|capacity_failures|wrapped_successes|frees|pool)=(\d+);',s)};assert len(counts)==8;counts.update(actual_source_bodies=True,omitted_definitions=[],allocation_failure_injected=False);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
