"""ASan/UBSan original established-count scans, frames and sequential output-alias controls."""
import argparse,pathlib,json,sys,shlex,re,concurrent.futures
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';jobs=[]
for fn in ['tcpMibGetTcpCurrEstab','mib2GetTcpCurrEstab']:
 d=w/fn;d.mkdir();unit=proof/fn/'original-unit.c';control=d/'control.c';code=r'''
#include "UNIT"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(SOCKET_MAX_COUNT==16 && sizeof(uint_t)==4 && sizeof(TcpState)==4 && sizeof(MibVariant)==8 && _Alignof(MibVariant)==1 && sizeof(size_t)==8,"Reviewed layout");
static unsigned long calls;
static NetContext ctx,expected_context;
static int match(const Socket *s){return s->type==SOCKET_TYPE_STREAM && (!MIB2 || (s->localIpAddr.length!=16 && s->remoteIpAddr.length!=16)) && (s->state==TCP_STATE_ESTABLISHED || s->state==TCP_STATE_CLOSE_WAIT);}
static void check(unsigned want,unsigned slot){
 union {unsigned char bytes[16];MibVariant zero;struct __attribute__((packed)){unsigned char pad;MibVariant value;} one;struct __attribute__((packed)){unsigned char pad[3];MibVariant value;} three;} storage;
 MibVariant *out=slot==0?&storage.zero:slot==1?&storage.one.value:&storage.three.value;unsigned char expected[16];memset(storage.bytes,0xa5,16);memcpy(expected,storage.bytes,16);memcpy(expected+slot,&want,4);memcpy(&expected_context,&ctx,sizeof ctx);netDefaultContext=&ctx;
 static const size_t readonly_len=SIZE_MAX;error_t e=FUNCTION(NULL,(const uint8_t *)&netDefaultContext,SIZE_MAX,out,(size_t *)&readonly_len);calls++;
 assert(e==NO_ERROR && !memcmp(storage.bytes,expected,16) && !memcmp(&ctx,&expected_context,sizeof ctx) && netDefaultContext==&ctx && readonly_len==SIZE_MAX);
}
static void alias_check(size_t offset){
 memcpy(&expected_context,&ctx,sizeof ctx);unsigned n=0;memcpy((unsigned char *)&expected_context+offset,&n,4);
 for(unsigned k=0;k<16;k++)if(match(&expected_context.socketTable[k])){n++;memcpy((unsigned char *)&expected_context+offset,&n,4);}
 netDefaultContext=&ctx;error_t e=FUNCTION(NULL,NULL,0,(MibVariant *)(void *)((unsigned char *)&ctx+offset),(size_t *)&netDefaultContext);calls++;
 assert(e==NO_ERROR && n<=16 && !memcmp(&ctx,&expected_context,sizeof ctx) && netDefaultContext==&ctx);
}
int main(void){
 memset(&ctx,0xa5,sizeof ctx);unsigned slots[]={0,1,3};
 for(unsigned state=0;state<2;state++)for(unsigned mask=0;mask<65536;mask++){
  for(unsigned k=0;k<16;k++){ctx.socketTable[k].type=SOCKET_TYPE_STREAM;ctx.socketTable[k].state=(mask&(1u<<k))?(state?TCP_STATE_CLOSE_WAIT:TCP_STATE_ESTABLISHED):TCP_STATE_CLOSED;ctx.socketTable[k].localIpAddr.length=(k&1)?16:4;ctx.socketTable[k].remoteIpAddr.length=4;}
  check((unsigned)__builtin_popcount(mask & (MIB2?0x5555u:0xffffu)),slots[mask%3]);
 }
 const unsigned types[]={0,1,2,4,0x80000000u,UINT32_MAX};
 const unsigned states[]={0,TCP_STATE_ESTABLISHED,TCP_STATE_CLOSE_WAIT,11,0x80000000u,UINT32_MAX};
 const size_t sizes[]={0,4,16,SIZE_MAX};
 for(unsigned k=0;k<16;k++)for(unsigned t=0;t<6;t++)for(unsigned s=0;s<6;s++)for(unsigned l=0;l<4;l++)for(unsigned q=0;q<4;q++){
  for(unsigned i=0;i<16;i++)ctx.socketTable[i].type=SOCKET_TYPE_UNUSED;
  Socket *x=&ctx.socketTable[k];x->type=types[t];x->state=(TcpState)states[s];x->localIpAddr.length=sizes[l];x->remoteIpAddr.length=sizes[q];
  unsigned want=(types[t]==1 && (states[s]==TCP_STATE_ESTABLISHED || states[s]==TCP_STATE_CLOSE_WAIT) && (!MIB2 || (sizes[l]!=16 && sizes[q]!=16)));check(want,slots[(k+t+s+l+q)%3]);
 }
 for(unsigned k=0;k<16;k++)for(unsigned field=0;field<4;field++)for(unsigned pattern=0;pattern<4;pattern++){
  for(unsigned j=0;j<16;j++){ctx.socketTable[j].type=((j+pattern)%3)?SOCKET_TYPE_STREAM:SOCKET_TYPE_UNUSED;ctx.socketTable[j].state=(j&1)?TCP_STATE_ESTABLISHED:TCP_STATE_CLOSE_WAIT;ctx.socketTable[j].localIpAddr.length=4;ctx.socketTable[j].remoteIpAddr.length=(pattern==3 && (j&1))?16:4;}
  void *p=field==0?(void *)&ctx.socketTable[k].type:field==1?(void *)&ctx.socketTable[k].state:field==2?(void *)&ctx.socketTable[k].localIpAddr.length:(void *)&ctx.socketTable[k].remoteIpAddr.length;
  alias_check((size_t)((unsigned char *)p-(unsigned char *)&ctx));
 }
 static const NetContext readonly_context={0};MibVariant out;netDefaultContext=(NetContext *)&readonly_context;assert(FUNCTION(NULL,NULL,SIZE_MAX,&out,NULL)==NO_ERROR && out.gauge32==0);calls++;
 NetContext partial;for(unsigned i=0;i<16;i++)partial.socketTable[i].type=SOCKET_TYPE_UNUSED;netDefaultContext=&partial;assert(FUNCTION(NULL,NULL,SIZE_MAX,&out,NULL)==NO_ERROR && out.gauge32==0);calls++;
 assert(calls==140546UL);printf("actual_calls=%lu; all16-bit established masks, both counted states, fullwidth field edges, packed offsets0/1/3,256 output aliases, readonly and partial context, complete frames passed\n",calls);
}
''';code=code.replace('UNIT',str(unit)).replace('FUNCTION',fn).replace('MIB2','1' if fn.startswith('mib2') else '0');control.write_text(code);jobs.append((fn,d,unit,control))
def task(job):
 fn,d,unit,control=job;extra={src,unit,control,pathlib.Path(__file__),proof/'config/net_config.h',profile/'config/net_config.h',run/'run-inputs.json'};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
 try:
  a=shlex.split(src.read_text());a=[x.replace(str(profile/'config'),str(proof/'config')) for x in a];a.remove('-fsyntax-only');a[-1]=str(control);a+=['../Common/os_port_none.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run')
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
 text=(d/'run.log').read_text();assert 'actual_calls=140546;' in text;v.write_json(d/'result.json',{'actual_calls':140546});print(fn,text,flush=True)
with concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(task,jobs))
v.write_json(w/'result.json',{'actual_calls':281092,'scope':'Original two MIB scans and actual default-context getter in native-equivalent amalgamations. All65536 established masks with each counted state, IPv6 filter, fullwidth field edges, packed offsets0/1/3,512 sequential output aliases into socket type/state/length fields, readonly and partial contexts, entire context/output frames. Finite tests, not repair of Typed union warning.'})
