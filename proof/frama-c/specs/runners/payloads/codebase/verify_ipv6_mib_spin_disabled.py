"""Verify the IPv6-disabled constant-error branch with unrestricted ignored arguments."""
import argparse,pathlib,json,sys,shlex,csv,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();fn='ipMibSetIpv6RouterAdvertSpinLock';profile=run/'mibs__ip_mib_impl.c';target=profile/fn;src=target/'command.txt';evacmd=target/'eva'/fn/'command.txt';native=profile/'native-command.txt';config=w/'config';config.mkdir();h=config/'net_config.h';h.write_text((profile/'config/net_config.h').read_text()+'\n#undef IPV6_SUPPORT\n#define IPV6_SUPPORT DISABLED\n');entry=b/'contexts/ipv6_mib_spin_disabled.c';control=w/'control.c'
control.write_text('''#include "mibs/ip_mib_impl.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <string.h>
#include <stdio.h>
_Static_assert(IPV6_SUPPORT==DISABLED && IP_MIB_SUPPORT==ENABLED && sizeof(bool_t)==4 && _Alignof(MibVariant)==1,"Reviewed disabled profile");
int main(void) {
 unsigned long calls=0;unsigned char bytes[16],before[16];
 for(uint32_t bits=0;bits<65536;bits++) {
  uint32_t pattern=bits*65537U;bool_t commit;memcpy(&commit,&pattern,4);
  memset(bytes,(unsigned char)bits,sizeof bytes);memcpy(before,bytes,sizeof bytes);
  for(unsigned n=0;n<2;n++)for(unsigned ptr=0;ptr<2;ptr++) {
   size_t length=n?SIZE_MAX:0;const MibVariant *value=ptr?(const MibVariant *)(void *)(bytes+1):NULL;
   assert(ipMibSetIpv6RouterAdvertSpinLock(NULL,NULL,length,value,length,commit)==ERROR_WRITE_FAILED);calls++;
   assert(memcmp(bytes,before,sizeof bytes)==0);
  }
 }
 MibVariant fresh;assert(ipMibSetIpv6RouterAdvertSpinLock(NULL,NULL,SIZE_MAX,&fresh,0,INT_MIN)==ERROR_WRITE_FAILED);calls++;
 assert(calls==262145);printf("actual_calls=%lu; IPv6 disabled; NULL/uninitialized/unaligned ignored value, signed commit patterns, extreme ignored lengths and byte frames\\n",calls);
}
''')
def rewrite(a):return [x.replace(str(profile/'config'),str(config)) for x in a]
ind=w/'independent';ctx=w/'context';nat=w/'native'
for d in [ind,ctx,nat]:d.mkdir()
a=rewrite(shlex.split(src.read_text()));a[a.index('-wp-report-json')+1]=str(ind/'report.json');a[a.index('-wp-session')+1]=str(ind/'session');a+=['-print','-ocode',str(ind/'normalized.c')]
e=rewrite(shlex.split(evacmd.read_text()));old=next(x for x in e if x.endswith('/eva/'+fn+'/entry.c'));e[e.index(old)]=str(entry);e[e.index('-report-csv')+1]=str(ctx/'eva-properties.csv');e[e.index('-save')+1]=str(ctx/'eva.sav');i=e.index('-eva');e[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];c=a[a.index('-wp'):];i=c.index('-print');c=c[:i];c.remove('-wp-rte');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(ctx/'report.json');c[c.index('-wp-session')+1]=str(ctx/'session');c=['-no-eva']+c+['-then','-report','-report-csv',str(ctx/'properties.csv')]
nc=rewrite(shlex.split(native.read_text()));nc.remove('-fsyntax-only');nc[-1]=str(control);nc+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(nat/'control')]
extra={src,evacmd,native,h,entry,control,run/'run-inputs.json',run/'why3.conf'}|set((target/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 v.command_run(a,ind);v.command_run(e+['-then']+c,ctx);v.command_run(nc,nat,'compile');v.command_run([str(nat/'control')],nat,'run')
except (RuntimeError,subprocess.TimeoutExpired) as exc:status['error']=str(exc)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
if status.get('error'):raise RuntimeError(status['error'])
g=json.load((ind/'report.json').open());cg=json.load((ctx/'report.json').open());rs=[x for x in csv.DictReader((ctx/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];assert g and all(x['passed'] for x in g);assert all(x['passed'] for x in cg);assert rs and all(x['status']=='Valid' for x in rs);integrity=json.loads(subprocess.check_output(['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(ind/'report.json'),str(ind/'command.log'),'--functions',fn,'--allow-no-rte',fn]));assert 'actual_calls=262145;' in (nat/'run.log').read_text();v.write_json(w/'result.json',{'goals':g,'context_goals':cg,'checks':rs,'integrity':integrity,'actual_calls':262145,'scope':'IPv6 disabled constant-error branch; explicit no-direct-RTE exception, no input requirements, NULL and uninitialized value admitted.'});print('disabled',len(g),'independent',len(cg),'context',len(rs),'Valid',262145,'native',flush=True)
