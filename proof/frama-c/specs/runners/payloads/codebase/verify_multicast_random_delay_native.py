"""Check real delay wrappers, bounds, NULL fallback and complete context frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for item in json.load((b/'multicast-random-delay-contexts.json').open()):
 fn=item['fn'];profile=run/item['file'].replace('/','__');native=profile/'native-command.txt';work=out/fn;work.mkdir();control=work/'control.c';source=r'''#include "SOURCE"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0 && TICK==200,"Reviewed uint32 clock and tick");
static unsigned long calls;
static void check(uint32_t seed,unsigned slot,uint32_t maximum){
 NetContext contexts[3],expected[3];memset(contexts,(unsigned char)seed,sizeof contexts);
 contexts[slot].entropy=(seed&1)?UINT32_MAX-seed:seed*1048577U;
 for(unsigned k=0;k<36;k++)contexts[slot].randState.s[k]=(uint8_t)(seed+37*k);
 memcpy(expected,contexts,sizeof contexts);uint32_t reference=maximum>TICK?netGenerateRandRange(&expected[slot],0,maximum-TICK):0;
 systime_t actual=FUNCTION(&contexts[slot],maximum);calls++;
 assert(actual==reference && actual<=maximum);assert(maximum>TICK?actual<=maximum-TICK:actual==0);assert(memcmp(contexts,expected,sizeof contexts)==0);
 if(maximum<=TICK){assert(FUNCTION(NULL,maximum)==0);calls++;assert(FUNCTION(contexts+3,maximum)==0);calls++;assert(memcmp(contexts,expected,sizeof contexts)==0);}
}
int main(void){
 const uint32_t bounds[]={0,1,TICK-1,TICK,TICK+1,TICK+2,TICK+255,65535,65536,0x80000000U,UINT32_MAX-1,UINT32_MAX};
 for(unsigned seed=0;seed<256;seed++)for(unsigned slot=0;slot<3;slot++)for(unsigned k=0;k<sizeof bounds/sizeof bounds[0];k++)check(seed,slot,bounds[k]);
 for(unsigned seed=0;seed<4;seed++)for(unsigned slot=0;slot<3;slot++)for(uint32_t maximum=0;maximum<=512;maximum++)check(seed*85,slot,maximum);
 NetContext minimal;for(uint32_t maximum=0;maximum<=TICK;maximum++){assert(FUNCTION(&minimal,maximum)==0);calls++;}
 printf("actual_calls=%lu; helper delegation, inclusive bounds, NULL/one-past/minimally initialized fallback and complete frames passed\n",calls);
}
'''.replace('SOURCE',item['file']).replace('FUNCTION',fn).replace('TICK',item['prefix']+'_TICK_INTERVAL');control.write_text(source);extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(work/'inputs-before.json',before)
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net_misc.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(work/'control')]
 try:v.command_run(a,work,'compile');v.command_run([str(work/'control')],work,'run')
 finally:
  after=v.inputs(extra);v.write_json(work/'inputs-after.json',after);v.write_json(work/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(work/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;result={'function':fn,'actual_calls':int(m[1]),'scope':'All256 state-byte patterns, full uint32 edge partitions and all0..512 maxima on four seeds, three context slots; actual helper comparison; NULL/one-past/unwritten fallback; complete context frames; ASan/UBSan.'};results.append(result);v.write_json(work/'result.json',result);print(fn,text,flush=True)
v.write_json(out/'result.json',{'functions':results,'actual_calls':sum(x['actual_calls'] for x in results)})
