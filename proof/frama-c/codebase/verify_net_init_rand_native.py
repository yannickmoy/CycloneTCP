"""Original initializer field, counter, frame and input-dependency checks."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/net_misc.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(NET_RAND_SEED_SIZE>10 && sizeof(Eui64)==8,"Reviewed seed prefix and identifier extent");
static NetContext a,b,expected;static NetInterface iface,old_iface;static unsigned long calls,wraps,pairs;
static void invoke(NetContext *p){
 uint16_t previous=p->randState.counter;memcpy(&expected,p,sizeof expected);
 netInitRand(p);calls++;wraps+=previous==UINT16_MAX;
 assert(p->randState.counter==(uint16_t)(previous+1U));
 expected.randState.counter=p->randState.counter;memcpy(expected.randState.s,p->randState.s,36);
 assert(!memcmp(p,&expected,sizeof expected));
}
static void check(unsigned seed,unsigned mode){
 memset(&a,(seed+mode)&255,sizeof a);memset(&b,~(seed+mode)&255,sizeof b);memset(&iface,(seed+5)&255,sizeof iface);
 a.interfaces=&iface;b.interfaces=&iface;uint16_t counter=mode==0?(uint16_t)(seed*17U):mode==1?(uint16_t)~(seed*17U):UINT16_MAX;a.randState.counter=counter;b.randState.counter=counter;
 for(unsigned j=0;j<10;j++)a.randSeed[j]=b.randSeed[j]=(uint8_t)(seed+(seed>>8)*j+j*j);
 for(unsigned j=0;j<8;j++)iface.eui64.b[j]=(uint8_t)(seed*3+(mode+1)*j);
 memcpy(&old_iface,&iface,sizeof iface);
 invoke(&a);invoke(&b);pairs++;
 assert(!memcmp(a.randState.s,b.randState.s,36));assert(!memcmp(&iface,&old_iface,sizeof iface));
}
int main(void){
 for(unsigned seed=0;seed<2048;seed++)for(unsigned mode=0;mode<3;mode++)check(seed,mode);
 for(unsigned k=0;k<2;k++){
  NetContext partial;NetInterface partial_iface;
  partial.interfaces=&partial_iface;partial.randState.counter=k?UINT16_MAX:0;
  memset(&a,0,sizeof a);a.interfaces=&partial_iface;a.randState.counter=partial.randState.counter;
  for(unsigned j=0;j<10;j++)partial.randSeed[j]=a.randSeed[j]=(uint8_t)(j+k*127);
  for(unsigned j=0;j<8;j++)partial_iface.eui64.b[j]=(uint8_t)(j*17+k);
  netInitRand(&partial);calls++;wraps+=k!=0;invoke(&a);
  assert(partial.randState.counter==(k?0:1));assert(!memcmp(partial.randState.s,a.randState.s,36));
 }
 static const NetInterface readonly={.eui64={.b={0,1,2,3,4,5,6,7}}};
 memset(&a,0,sizeof a);a.interfaces=(NetInterface *)&readonly;invoke(&a);
 printf("calls=%lu; wraps=%lu; pairs=%lu; original bodies, counter bounds, state input dependencies, partial inputs and full context/interface frames passed\n",calls,wraps,pairs);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');text=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(calls|wraps|pairs)=(\d+);',text)};assert len(counts)==3;v.write_json(w/'result.json',{**counts,'original_sources':True,'omitted_definitions':[],'traps':[]});print(text,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
