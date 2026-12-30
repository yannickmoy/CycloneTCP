"""Exercise actual uptime getters and no-RTOS clock, with packed output frames."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for t in json.load((b/'mib-uptime-contexts.json').open()):
 file,fn=t['file'],t['fn'];d=out/fn;d.mkdir();profile=run/file.replace('/','__');native=profile/'native-command.txt';control=d/'control.c'
 control.write_text(f'''#include "{file}"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>
#if !defined(_OS_PORT_NONE_H) || defined(__linux__) || defined(__FreeBSD__) || defined(_WIN32)
#error Requires pinned no-RTOS clock body
#endif
_Static_assert(sizeof(systime_t)==4 && sizeof(MibVariant)==8 && _Alignof(MibVariant)==1 && OS_SYSTICKS_TO_MS(123)==123,"Reviewed profile");
static unsigned long calls;
static void check(uint32_t tick,unsigned seed,unsigned slot,unsigned lp){{
 unsigned char bytes[16],expected[16];memset(bytes,seed,sizeof bytes);memcpy(expected,bytes,sizeof bytes);
 uint32_t wanted=tick/10U;memcpy(expected+slot,&wanted,4);systemTicks=tick;
 static const size_t readonlyLength=SIZE_MAX;
 error_t error={fn}(NULL,NULL,SIZE_MAX,(MibVariant *)(void *)(bytes+slot),lp?(size_t *)&readonlyLength:NULL);calls++;
 assert(error==NO_ERROR && memcmp(expected,bytes,sizeof bytes)==0 && readonlyLength==SIZE_MAX && systemTicks==tick);
}}
int main(void){{
 unsigned slots[]={{0,1,3}};
 for(uint32_t bits=0;bits<65536;bits++)for(unsigned slot=0;slot<3;slot++)for(unsigned lp=0;lp<2;lp++)check(bits*65537U,bits,slots[slot],lp);
 uint32_t edges[]={{0,1,8,9,10,11,19,20,UINT32_MAX-1,UINT32_MAX}};
 for(unsigned k=0;k<10;k++)for(unsigned slot=0;slot<3;slot++)for(unsigned lp=0;lp<2;lp++)check(edges[k],k,slots[slot],lp);
 MibVariant fresh;size_t untouched;systemTicks=UINT32_MAX;
 assert({fn}(NULL,NULL,0,&fresh,&untouched)==NO_ERROR && fresh.timeTicks==UINT32_MAX/10U);calls++;
 union {{MibVariant value;size_t length;}} alias;memset(&alias,0xA5,sizeof alias);unsigned char before[sizeof alias];memcpy(before,&alias,sizeof alias);uint32_t wanted=UINT32_MAX/10U;memcpy(before,&wanted,4);systemTicks=UINT32_MAX;
 assert({fn}(NULL,NULL,SIZE_MAX,&alias.value,&alias.length)==NO_ERROR && memcmp(before,&alias,sizeof alias)==0);calls++;
 uint32_t exact;systemTicks=9;assert({fn}(NULL,NULL,0,(MibVariant *)(void *)&exact,NULL)==NO_ERROR && exact==0);calls++;
 assert(calls==393279UL);printf("actual_calls=%lu; packed offsets, exact member storage, ignored aliases, fresh output and full frames passed\\n",calls);
}}
''')
 helper=r.parent/'Common/os_port_none.c';extra={native,control,helper,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
 try:
  a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a += [str(helper),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run')
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);v.write_json(d/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(d/'run.log').read_text();assert 'actual_calls=393279;' in text;res={'function':fn,'actual_calls':393279,'inputs_unchanged':True};v.write_json(d/'result.json',res);results.append(res);print(fn,text,flush=True)
v.write_json(out/'result.json',{'functions':results,'actual_calls':sum(x['actual_calls'] for x in results),'scope':'Actual getter and Common no-RTOS clock body, no asynchronous writer, identity tick conversion; 65536 uint32 patterns, ten boundaries, packed offsets 0/1/3, NULL/read-only ignored length, ignored length/output alias, fresh output and exact uint32 storage. Complete output frames. Deterministic native quotient checks do not claim a post-call relation to a concurrently changing volatile clock.'})
