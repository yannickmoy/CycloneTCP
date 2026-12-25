"""Check token-wrapper delegation and byte frames; no randomness-quality claim."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'coap__coap_client_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "coap/coap_client_misc.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
#include <stddef.h>
#ifndef _OS_PORT_NONE_H
#error Requires pinned no-RTOS backend
#endif
static unsigned long wrapperCalls,directCalls;
static void initNet(NetContext *net,unsigned seed,int running){
 memset(net,(int)seed,sizeof *net);net->running=running;net->entropy=seed*16843009U;
 for(unsigned j=0;j<36;j++)net->randState.s[j]=(uint8_t)(seed+37*j);
}
static void frame(const unsigned char *old,const unsigned char *now,size_t size,size_t start,size_t length){
 for(size_t j=0;j<size;j++)if(!(j>=start && j-start<length))assert(old[j]==now[j]);
}
static void check(unsigned seed,int running,unsigned slot,unsigned length,unsigned offset){
 NetContext nets[3],reference[3],before[3];memset(nets,(int)seed,sizeof nets);initNet(&nets[slot],seed,running);memcpy(reference,nets,sizeof nets);memcpy(before,nets,sizeof nets);
 CoapClientContext context;memset(&context,(int)seed,sizeof context);context.netContext=&nets[slot];unsigned char clientBefore[sizeof context];memcpy(clientBefore,&context,sizeof context);
 uint8_t bytes[22],other[22],bytesBefore[22];memset(bytes,0x55,sizeof bytes);memset(other,0xaa,sizeof other);CoapMessageHeader *header=(CoapMessageHeader *)(bytes+offset);header->tokenLen=length;memcpy(bytesBefore,bytes,sizeof bytes);
 netGetRandData(&reference[slot],other+offset+4,length);directCalls++;
 coapClientGenerateToken(&context,header);wrapperCalls++;
 assert(memcmp(nets,reference,sizeof nets)==0);assert(memcmp(bytes+offset+4,other+offset+4,length)==0);assert(memcmp(clientBefore,&context,sizeof context)==0);frame(bytesBefore,bytes,sizeof bytes,offset+4,length);
 size_t state=slot*sizeof(NetContext)+offsetof(NetContext,randState)+offsetof(NetRandState,s);frame((unsigned char *)before,(unsigned char *)nets,sizeof nets,state,length?36:0);
}
static void stateAlias(unsigned seed,unsigned offset,unsigned length){
 NetContext net,reference,before;initNet(&net,seed,INT_MIN);CoapClientContext context;context.netContext=&net;
 size_t state=offsetof(NetContext,randState)+offsetof(NetRandState,s);CoapMessageHeader *header=(CoapMessageHeader *)((uint8_t *)&net+state+offset-4);header->tokenLen=length;memcpy(&reference,&net,sizeof net);memcpy(&before,&net,sizeof net);
 netGetRandData(&reference,(uint8_t *)&reference+state+offset,length);directCalls++;
 coapClientGenerateToken(&context,header);wrapperCalls++;
 assert(memcmp(&net,&reference,sizeof net)==0);frame((unsigned char *)&before,(unsigned char *)&net,sizeof net,state,length?36:0);
}
static void clientPointerAlias(unsigned seed,unsigned length){
 struct Bundle { uint8_t guard[8];CoapClientContext client; } bundle;
 NetContext net,reference;initNet(&net,seed,1);memcpy(&reference,&net,sizeof net);memset(&bundle,0x55,sizeof bundle);bundle.client.netContext=&net;
 size_t output=offsetof(struct Bundle,client)+offsetof(CoapClientContext,netContext);assert(output>=4 && output+length<=sizeof bundle);
 CoapMessageHeader *header=(CoapMessageHeader *)((uint8_t *)&bundle+output-4);header->tokenLen=length;unsigned char before[sizeof bundle];memcpy(before,&bundle,sizeof bundle);uint8_t expected[15];
 netGetRandData(&reference,expected,length);directCalls++;coapClientGenerateToken(&bundle.client,header);wrapperCalls++;
 assert(memcmp(&net,&reference,sizeof net)==0);assert(memcmp((uint8_t *)&bundle+output,expected,length)==0);frame(before,(unsigned char *)&bundle,sizeof bundle,output,length);
}
int main(void){
 _Static_assert(sizeof(CoapMessageHeader)==4,"Reviewed header layout");const int flags[]={INT_MIN,-1,0,1,INT_MAX};
 for(unsigned seed=0;seed<256;seed++)for(unsigned flag=0;flag<5;flag++)for(unsigned slot=0;slot<3;slot++)for(unsigned n=0;n<16;n++)for(unsigned offset=0;offset<2;offset++)check(seed,flags[flag],slot,n,offset);
 for(unsigned seed=0;seed<256;seed++)for(unsigned offset=4;offset<36;offset++){stateAlias(seed,offset,0);stateAlias(seed,offset,1);stateAlias(seed,offset,36-offset<15?36-offset:15);}
 for(unsigned seed=0;seed<256;seed++)for(unsigned n=0;n<16;n++)clientPointerAlias(seed,n);
 static const NetContext readonly={.running=1};static const CoapMessageHeader empty={.tokenLen=0};static const CoapClientContext readonlyClient={.netContext=(NetContext *)&readonly};
 coapClientGenerateToken((CoapClientContext *)&readonlyClient,(CoapMessageHeader *)&empty);wrapperCalls++;assert(readonly.running==1);
 NetContext fresh;fresh.running=INT_MAX;CoapClientContext client;client.netContext=&fresh;CoapMessageHeader header;header.tokenLen=0;coapClientGenerateToken(&client,&header);wrapperCalls++;
 printf("wrapper_calls=%lu; direct_calls=%lu; actual_calls=%lu; delegation, readonly zero, bitfield/state and pointer aliases passed\n",wrapperCalls,directCalls,wrapperCalls+directCalls);
}
''')
extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a += ['core/net.c','core/net_misc.c','../Common/os_port_none.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'wrapper_calls=(\d+); direct_calls=(\d+); actual_calls=(\d+);',text);assert m and int(m[1])==151554 and int(m[2])==151552;v.write_json(out/'result.json',{'wrapper_calls':int(m[1]),'direct_calls':int(m[2]),'actual_calls':int(m[3]),'inputs_unchanged':True,'scope':'Actual token wrapper vs actual netGetRandData delegation, full byte frames,256 state/entropy patterns, five signed running flags, three slots, all16 four-bit lengths,two packed offsets; all32 state offsets4..35 at zero/one/max<=15 lengths; output aliases into client netContext pointer, read-only client/network/header at zero and minimal unwritten state/header fields. ASan/UBSan, no randomness-quality theorem.'});print(text)
