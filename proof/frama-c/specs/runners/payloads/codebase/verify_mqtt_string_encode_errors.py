"""Prove all rejecting modular-capacity paths of the MQTT string serializer."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();fn='mqttSerializeString';target=run/'mqtt__mqtt_client_misc.c'/fn;src=target/'command.txt';evafile=target/'eva'/fn/'command.txt';nativefile=target.parent/'native-command.txt'
spec=r'''/*@
 requires \valid_read(pos);
 requires \initialized(pos);
 requires (size_t)(*pos+2+stringLen) > bufferLen;
 terminates \true;
 exits \false;
 assigns \result \from indirect:pos,indirect:*pos,indirect:stringLen,indirect:bufferLen;
 ensures \result == ERROR_BUFFER_OVERFLOW;
 ensures *pos == \old(*pos);
*/'''
def replace(s,new):
 i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();return s[:start]+new+'\n'+s[i:]
views={};extra={src,evafile,nativefile,pathlib.Path(__file__),run/'why3.conf',target.parent/'config/net_config.h'}
for mode in ['positive','false-post']:
 d=w/mode;d.mkdir();mc=d/'mqtt_client_misc.c';mh=d/'mqtt_client_misc.h';sp=spec if mode=='positive' else spec.replace('ensures \\result == ERROR_BUFFER_OVERFLOW;','ensures \\result == NO_ERROR;').replace(' ensures *pos == \\old(*pos);\n','')
 for old,new in [(r/'mqtt/mqtt_client_misc.c',mc),(r/'mqtt/mqtt_client_misc.h',mh)]:
  original=old.read_text();s=replace(original,sp);assert v.verify.tokens(original)==v.verify.tokens(s)
  if old.suffix=='.c':s=s.replace('#include "mqtt/mqtt_client_misc.h"',f'#include "{mh}"')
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
 a=shlex.split(src.read_text());a[a.index('mqtt/mqtt_client_misc.c')]=str(mc);a[a.index('-wp-report-json')+1]=str(d/'report.json');a[a.index('-wp-session')+1]=str(d/'session')
 if mode=='false-post':a+=['-wp-prop','@ensures']
 checked(a,d);g=json.load((d/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))]
 if mode=='positive':assert all(x['passed'] for x in g) and any('_assert_rte' in x['goal'] for x in g)
 else:assert len(g)==1 and not g[0]['passed']
 results[mode]=g;print(mode,sum(x['passed'] for x in g),len(g),flush=True)
d=w/'context';d.mkdir();entry=d/'entry.c';entry.write_text('#include "'+str(views['positive'][1])+'"\n'+r'''#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {
 size_t pos=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX-2),old=pos;
 error_t e=mqttSerializeString(NULL,0,&pos,NULL,0);
 /*@ assert full_position: e==ERROR_BUFFER_OVERFLOW && pos==old; */
 size_t n=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX-2);pos=0;
 e=mqttSerializeString(NULL,0,&pos,NULL,n);
 /*@ assert full_length: e==ERROR_BUFFER_OVERFLOW && pos==0; */
 pos=SIZE_MAX;e=mqttSerializeString(NULL,0,&pos,NULL,0);
 /*@ assert wrapped_position: e==ERROR_BUFFER_OVERFLOW && pos==SIZE_MAX; */
 pos=0;e=mqttSerializeString(NULL,0,&pos,NULL,SIZE_MAX);
 /*@ assert wrapped_length: e==ERROR_BUFFER_OVERFLOW && pos==0; */
 pos=SIZE_MAX-1;e=mqttSerializeString(NULL,0,&pos,NULL,1);
 /*@ assert double_wrap: e==ERROR_BUFFER_OVERFLOW && pos==SIZE_MAX-1; */
 uint8_t data[1];static const size_t readonly=1;
 e=mqttSerializeString(NULL,1,(size_t *)&readonly,data,0);
 /*@ assert readonly_error: e==ERROR_BUFFER_OVERFLOW && readonly==1; */
 /*@ assert source_unwritten: !\initialized(&data[0]); */
 /*@ assert deliberately_false: e==NO_ERROR; */
}
''');extra.add(entry);a=shlex.split(evafile.read_text());a[a.index(str(target/'eva'/fn/'entry.c'))]=str(entry);a[a.index('-report-csv')+1]=str(d/'properties.csv');a[a.index('-save')+1]=str(d/'eva.sav');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];a[a.index('-report-csv')+1]=str(d/'eva-properties.csv')
c=shlex.split(src.read_text());c=['-no-eva']+c[c.index('-wp'):];c.remove('-wp-rte');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-script')+1]='init';c[c.index('-wp-report-json')+1]=str(d/'report.json');c[c.index('-wp-session')+1]=str(d/'session');c+=['-then','-report','-report-csv',str(d/'properties.csv')];checked(a+['-then']+c,d)
g=json.load((d/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];assert all(x['passed'] for x in g if 'deliberately_false' not in x['goal']);results['context_goals']=g

rows=list(csv.DictReader((d/'properties.csv').open(),delimiter='\t'));cs=[x for x in rows if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='user assertion'];ps=[x for x in rows if x['function']=='proofEvaGeneratedEntry' and 'precondition' in x['property kind']];deps=[x for x in rows if x['function']==fn and x['property kind']=='from clause'];assert collections.Counter(x['status'] for x in cs)=={'Valid':7,'Invalid or unreachable':1};assert ps and all(x['status']=='Valid' for x in ps);assert len(deps)==1 and deps[0]['status']=='Valid';results['context']={'controls':cs,'preconditions':ps,'from':deps};print('Seven genuine assertions and From clause pass; false assertion rejected.',flush=True)
nativeentry=d/'native-entry.c';s=entry.read_text().replace('#include <__fc_builtin.h>','extern unsigned long long Frama_C_unsigned_long_long_interval(unsigned long long min,unsigned long long max);');nativeentry.write_text(s);extra.add(nativeentry);a=shlex.split(nativefile.read_text());a[-1]=str(nativeentry);a[1:1]=['-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration'];before=v.inputs(extra);v.write_json(d/'native-inputs-before.json',before);v.command_run(a,d,'native-types');after=v.inputs(extra);v.write_json(d/'native-inputs-after.json',after);assert before==after;v.write_json(w/'result.json',results)
