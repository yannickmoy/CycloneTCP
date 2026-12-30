"""ASan/UBSan original SACK update: scalar-copy oracle, permitted aliases and complete object frames."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/tcp_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(TcpSackBlock)==8 && TCP_MAX_SACK_BLOCKS==4 && sizeof(uint_t)==4,"Reviewed profile");
static Socket actual,expected;
static unsigned long calls;
static int cmp(uint32_t a,uint32_t b){uint32_t d=a-b;return d==0?0:((d&0x80000000U)?-1:1);}
static void ref(Socket *s,uint32_t *l,uint32_t *r){
 unsigned i=0;
 while(i<s->sackBlockCount){
  if(cmp(*r,s->sackBlock[i].leftEdge)>=0 && cmp(*l,s->sackBlock[i].rightEdge)<=0){
   if(cmp(s->sackBlock[i].leftEdge,*l)<0)*l=s->sackBlock[i].leftEdge;
   if(cmp(s->sackBlock[i].rightEdge,*r)>0)*r=s->sackBlock[i].rightEdge;
   TcpSackBlock snapshot[4];for(unsigned j=0;j<4;j++)snapshot[j]=s->sackBlock[j];
   for(unsigned j=i;j<3;j++)s->sackBlock[j]=snapshot[j+1];
   s->sackBlockCount--;
  }else i++;
 }
 if(cmp(*l,s->rcvNxt)>0){
  TcpSackBlock snapshot[4];for(unsigned j=0;j<4;j++)snapshot[j]=s->sackBlock[j];
  for(unsigned j=1;j<4;j++)s->sackBlock[j]=snapshot[j-1];
  s->sackBlock[0].leftEdge=*l;s->sackBlock[0].rightEdge=*r;
  if(s->sackBlockCount<4)s->sackBlockCount++;
 }
}
static void run(uint32_t bits,unsigned count,unsigned alias){
 memset(&actual,0x39,sizeof actual);actual.sackBlockCount=count;
 actual.rcvNxt=bits*65537U;
 for(unsigned j=0;j<4;j++){actual.sackBlock[j].leftEdge=bits+j*0x3fffffffU;actual.sackBlock[j].rightEdge=bits*65537U+j*0x80000001U;}
 uint32_t l=bits*65537U+1,r=bits*0xffff0001U+0x80000000U;
 uint32_t el=l,er=r;memcpy(&expected,&actual,sizeof actual);
 uint32_t *lp=&l,*rp=&r,*elp=&el,*erp=&er;
 switch(alias){
 case 1:rp=lp;erp=elp;break;
 case 2:lp=&actual.sackBlock[bits%4].leftEdge;elp=&expected.sackBlock[bits%4].leftEdge;break;
 case 3:rp=&actual.sackBlock[bits%4].rightEdge;erp=&expected.sackBlock[bits%4].rightEdge;break;
 case 4:lp=&actual.rcvNxt;elp=&expected.rcvNxt;break;
 case 5:rp=&actual.rcvNxt;erp=&expected.rcvNxt;break;
 case 6:lp=&actual.sackBlock[bits%4].rightEdge;elp=&expected.sackBlock[bits%4].rightEdge;rp=lp;erp=elp;break;
 }
 ref(&expected,elp,erp);tcpUpdateSackBlocks(&actual,lp,rp);
 assert(actual.sackBlockCount<=4 && !memcmp(&actual,&expected,sizeof actual) && l==el && r==er);calls++;
}
int main(void){
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned count=0;count<=4;count++)for(unsigned alias=0;alias<7;alias++)run(bits,count,alias);
 static const Socket ro={.sackBlockCount=0,.rcvNxt=UINT32_MAX};static const uint32_t rl=UINT32_MAX;
 tcpUpdateSackBlocks((Socket *)&ro,(uint32_t *)&rl,NULL);calls++;
 Socket partial;partial.sackBlockCount=0;partial.rcvNxt=0;
 tcpUpdateSackBlocks(&partial,(uint32_t *)&partial.sackBlockCount,NULL);assert(partial.sackBlockCount==0);calls++;
 memset(&actual,0,sizeof actual);actual.sackBlock[0].leftEdge=0x12345678U;actual.sackBlock[1].leftEdge=0x87654321U;
 uint32_t left=1,right=2;tcpUpdateSackBlocks(&actual,&left,&right);assert(actual.sackBlock[1].leftEdge==0x12345678U);calls++;
 memset(&actual,0,sizeof actual);static const uint32_t il=1,ir=2;
 tcpUpdateSackBlocks(&actual,(uint32_t *)&il,(uint32_t *)&ir);assert(actual.sackBlockCount==1);calls++;
 memset(&actual,0,sizeof actual);left=1;tcpUpdateSackBlocks(&actual,&left,(uint32_t *)&actual.sackBlockCount);assert(actual.sackBlockCount==1 && actual.sackBlock[0].rightEdge==0);calls++;
 printf("actual_calls=%lu; fullwidth patterns, scalar-copy oracle, aliases, readonly/partial inputs, complete frames passed\n",calls);
}
''')
extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/tcp_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(w/'result.json',{'actual_calls':int(m[1]),'scope':'Actual source and native libc memmove; scalar-copy oracle shares branch structure, not an independent SACK semantics specification. Complete object/edge comparisons; count bound; seven alias modes and readonly/partial controls.'});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
