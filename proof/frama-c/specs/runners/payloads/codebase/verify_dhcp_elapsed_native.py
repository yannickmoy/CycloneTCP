"""Check actual DHCP elapsed-time helpers against wide modular arithmetic and byte-order oracles."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();records=[]
for x in json.load((b/'dhcp-elapsed-contexts.json').open()):
 fn=x['fn'];v6=x['divisor']==10;work=out/fn;work.mkdir();profile=run/x['file'].replace('/','__');native=profile/'native-command.txt';control=work/'control.c'
 text=r'''#include "FILE"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
extern volatile systime_t systemTicks;
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && sizeof(uint16_t)==2,"Reviewed scalar layouts");
_Static_assert(__BYTE_ORDER__==__ORDER_LITTLE_ENDIAN__,"Reviewed x86_64 little-endian host");
static uint16_t oracle(uint32_t tick,uint32_t start,unsigned zero) {
 uint64_t delta=((uint64_t)tick+UINT64_C(0x100000000)-start)%UINT64_C(0x100000000);uint64_t time=zero?0:delta/DIVISOR;
 if(time>65535)time=65535;return (uint16_t)(((time%256)*256)+(time/256));
}
int main(void) {
 CONTEXT context,saved;unsigned long calls=0;
 for(unsigned part=0;part<3;part++)for(uint32_t seed=0;seed<65536;seed++)for(unsigned di=0;di<6;di++)COUNTLOOP {
  uint32_t start=part==0?seed:part==1?(seed<<16)|seed:UINT32_MAX-seed;
  uint32_t deltas[]={seed,seed*DIVISOR,seed*DIVISOR+DIVISOR-1,65535U*DIVISOR,65535U*DIVISOR-1,UINT32_MAX-seed};uint32_t tick=(uint32_t)((uint64_t)start+deltas[di]);
  memset(&context,seed%256,sizeof context);context.STAMP=start;COUNTSET systemTicks=tick;memcpy(&saved,&context,sizeof context);
  assert(FUNCTION(&context)==oracle(tick,start,ZERO));calls++;assert(memcmp(&context,&saved,sizeof context)==0);assert(systemTicks==tick);
 }
 for(unsigned i=0;i<4;i++) {
  static const CONTEXT readonly={.STAMP=UINT32_MAX,CONSTCOUNT};systemTicks=i==0?0:i==1?UINT32_MAX:i==2?65535U*DIVISOR-2:65535U*DIVISOR;
  uint32_t tick=systemTicks;assert(FUNCTION((CONTEXT *)&readonly)==oracle(tick,UINT32_MAX,0));calls++;assert(systemTicks==tick);
 }
 assert(calls==CALLSUL);printf("actual_calls=%lu; modular elapsed-time saturation, network byte order and whole-context frames passed\n",calls);
}
'''
 replacements={'FILE':x['file'],'DIVISOR':str(x['divisor'])+'U','CONTEXT':x['context'],'STAMP':x['stamp'],'FUNCTION':fn,'COUNTLOOP':'for(unsigned ci=0;ci<4;ci++)' if v6 else '', 'COUNTSET':'uint32_t counts[]={0,1,seed,UINT32_MAX};context.retransmitCount=counts[ci];' if v6 else '', 'ZERO':'context.retransmitCount==0' if v6 else '0','CONSTCOUNT':'.retransmitCount=1' if v6 else '', 'CALLS':str(3*65536*6*(4 if v6 else 1)+4)}
 for old,new in replacements.items():text=text.replace(old,new)
 control.write_text(text);extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),b/'dhcp-elapsed-contexts.json'};before=v.inputs(extra);v.write_json(work/'inputs-before.json',before)
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../Common/os_port_none.c','../Common/cpu_endian.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(work/'control')]
 try:v.command_run(a,work,'compile');v.command_run([str(work/'control')],work,'run')
 finally:
  after=v.inputs(extra);v.write_json(work/'inputs-after.json',after);v.write_json(work/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(work/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==int(replacements['CALLS']);record={'function':fn,'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Three uint32 start-time partitions; all uint16 elapsed-value seeds; six modular-delta patterns covering division boundaries, saturation seam and wraparound; v6 count zero/one/seed/UINT32_MAX. Wide uint64 modular/saturation oracle and arithmetic byte swap; complete context and tick frames per sweep call; four actual static-const context controls. ASan/UBSan.'};v.write_json(work/'result.json',record);records.append(record);print(fn,text,flush=True)
v.write_json(out/'result.json',{'functions':records,'actual_calls':sum(x['actual_calls'] for x in records)})
