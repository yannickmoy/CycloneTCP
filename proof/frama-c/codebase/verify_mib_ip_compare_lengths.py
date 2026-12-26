"""Prove the no-payload IP comparison paths without restricting the size_t length domain."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();fn='mibCompIpAddr';target=run/'mibs__mib_common.c'/fn;src=target/'command.txt';evafile=target/'eva'/fn/'command.txt';nativefile=target.parent/'native-command.txt'
spec=r'''/*@
 requires \valid_read(&ipAddr1->length);
 requires \valid_read(&ipAddr2->length);
 requires \initialized(&ipAddr1->length);
 requires \initialized(&ipAddr2->length);
 requires ipAddr1->length != ipAddr2->length || ipAddr1->length == 0;
 terminates \true;
 exits \false;
 assigns \result \from indirect:ipAddr1,indirect:ipAddr2,indirect:ipAddr1->length,indirect:ipAddr2->length;
 ensures \result == (ipAddr1->length < ipAddr2->length ? -1 : (ipAddr1->length > ipAddr2->length ? 1 : 0));
*/'''
def replace(s,new):
 i=s.index('int_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();return s[:start]+new+'\n'+s[i:]
views={};extra={src,evafile,nativefile,pathlib.Path(__file__),run/'why3.conf',target.parent/'config/net_config.h'}
for mode in ['positive','false-post']:
 d=w/mode;d.mkdir();mc=d/'mib_common.c';mh=d/'mib_common.h';sp=spec if mode=='positive' else spec.replace('ensures \\result == (ipAddr1->length < ipAddr2->length ? -1 : (ipAddr1->length > ipAddr2->length ? 1 : 0));','ensures \\result == 17;')
 for old,new in [(r/'mibs/mib_common.c',mc),(r/'mibs/mib_common.h',mh)]:
  original=old.read_text();s=replace(original,sp);assert v.verify.tokens(original)==v.verify.tokens(s)
  if old.suffix=='.c':s=s.replace('#include "mibs/mib_common.h"',f'#include "{mh}"')
  new.write_text(s);extra.add(new)
 views[mode]=(d,mc,mh)
a=shlex.split(nativefile.read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];old=subprocess.check_output(a,cwd=r)
for mode,(d,mc,mh) in views.items():
 c=list(a);c[-1]=str(mc);new=subprocess.check_output(c,cwd=r);assert old==new;v.write_json(d/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
def checked(a,d):
 before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
 return status
results={}
for mode,(d,mc,mh) in views.items():
 a=shlex.split(src.read_text());a[a.index('mibs/mib_common.c')]=str(mc);a[a.index('-wp-report-json')+1]=str(d/'report.json');a[a.index('-wp-session')+1]=str(d/'session')
 if mode=='false-post':a+=['-wp-prop','@ensures']
 checked(a,d);g=json.load((d/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))]
 if mode=='positive':assert all(x['passed'] for x in g) and any('_assert_rte' in x['goal'] for x in g)
 else:assert len(g)==1 and not g[0]['passed']
 results[mode]=g;print(mode,sum(x['passed'] for x in g),len(g),flush=True)
d=w/'context';d.mkdir();entry=d/'entry.c';entry.write_text('#include "'+str(views['positive'][1])+'"\n'+r'''#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 IpAddr a,b;size_t n=(size_t)Frama_C_unsigned_long_long_interval(1,SIZE_MAX);
 a.length=0;b.length=n;
 int_t result=mibCompIpAddr(&a,&b);
 /*@ assert less: result==-1; */
 result=mibCompIpAddr(&b,&a);
 /*@ assert greater: result==1; */
 b.length=0;result=mibCompIpAddr(&a,&b);
 /*@ assert empty: result==0; */
 result=mibCompIpAddr(&a,&a);
 /*@ assert self: result==0; */
 static const IpAddr readonly={.length=0};a.length=SIZE_MAX;
 result=mibCompIpAddr(&readonly,&a);
 /*@ assert readonly_less: result==-1; */
 /*@ assert frame: a.length==SIZE_MAX && b.length==0 && readonly.length==0; */
 /*@ assert deliberately_false: result==17; */
}
''');extra.add(entry);a=shlex.split(evafile.read_text());a[a.index(str(target/'eva'/fn/'entry.c'))]=str(entry);a[a.index('-report-csv')+1]=str(d/'properties.csv');a[a.index('-save')+1]=str(d/'eva.sav');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];checked(a,d)
rows=list(csv.DictReader((d/'properties.csv').open(),delimiter='\t'));cs=[x for x in rows if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='user assertion'];ps=[x for x in rows if x['function']=='proofEvaGeneratedEntry' and 'precondition' in x['property kind']];deps=[x for x in rows if x['function']==fn and x['property kind']=='from clause'];assert collections.Counter(x['status'] for x in cs)=={'Valid':6,'Invalid or unreachable':1};assert ps and all(x['status']=='Valid' for x in ps);assert len(deps)==1 and deps[0]['status']=='Valid';results['context']={'controls':cs,'preconditions':ps,'from':deps};print('Six genuine assertions and From clause pass; false assertion rejected.',flush=True)
# Preserve the actual builtin signature in a native syntax check.
nativeentry=d/'native-entry.c';s=entry.read_text().replace('#include <__fc_builtin.h>','extern unsigned long long Frama_C_unsigned_long_long_interval(unsigned long long min,unsigned long long max);');nativeentry.write_text(s);extra.add(nativeentry);a=shlex.split(nativefile.read_text());a[-1]=str(nativeentry);a[1:1]=['-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration'];before=v.inputs(extra);v.write_json(d/'native-inputs-before.json',before);v.command_run(a,d,'native-types');after=v.inputs(extra);v.write_json(d/'native-inputs-after.json',after);assert before==after;v.write_json(w/'result.json',results)
