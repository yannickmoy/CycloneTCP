"""Investigate IPv6 hexadecimal parsing with the actual endian helper in Typed."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--mode',choices=['general','fields'],default='general');p.add_argument('--context',choices=['full','target'],default='full');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);(view/'ipv6').mkdir();(view/'common').mkdir();fn='ipv6StringToAddr';profile=run/'ipv6__ipv6.c';target=profile/fn
spec=r'''/*@
 requires valid_read_string(str);
 requires \initialized(str+(0 .. strlen(str)));
 requires \valid(ipAddr);
 requires \separated(str+(0 .. strlen(str)),ipAddr);
 terminates \true;
 exits \false;
 assigns \result \from str[0 .. strlen(str)],indirect:str,indirect:str[0 .. strlen(str)];
 assigns ipAddr->w[0 .. 7] \from ipAddr->w[0 .. 7],str[0 .. strlen(str)],indirect:str,indirect:ipAddr,indirect:str[0 .. strlen(str)];
 ensures \result==NO_ERROR || \result==ERROR_INVALID_SYNTAX;
 ensures \result==NO_ERROR ==> \initialized(ipAddr->w+(0 .. 7));
*/
'''
if args.mode=='fields':spec=spec.replace(' requires \\valid(ipAddr);',' requires \\valid(ipAddr);\n requires \\valid(ipAddr->w+(0 .. 7));')
files=['ipv6/ipv6.c','ipv6/ipv6.h','core/net.h','core/net_misc.h','core/ip.h']
for name in files:
 old=(r/name).read_text();s=old
 if name.startswith('ipv6/'):
  i=s.index('error_t '+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+spec+s[i:]
 if name=='ipv6/ipv6.c':
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']]
  body=body.replace('loop invariant 0 <= j <= n <= 8;',r'loop invariant 0 <= j <= n <= 8;'+'\n       loop invariant parsing_status: error==NO_ERROR;',1)
  body=body.replace(r'loop invariant 0 <= str - \at(str,Pre) <= \at(strlen(str),Pre);',r'loop invariant valid_read_string(str);'+'\n       '+r'loop invariant initialized_suffix: \initialized(str+(0 .. strlen(str)));'+'\n       '+r'loop invariant 0 <= str - \at(str,Pre) <= \at(strlen(str),Pre);')
  s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in files:
  if h.endswith('.h'):s=s.replace('#include "'+h+'"','#include "'+str(view/h)+'"')
 (view/name).write_text(s)
for name in ['cpu_endian.c','cpu_endian.h']:
 old=(r.parent/'Common'/name).read_text();s=old;i=s.index('uint16_t swapInt16(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "cpu_endian.h"','#include "'+str(view/'common/cpu_endian.h')+'"');(view/'common'/name).write_text(s)
(view/'profile.h').write_text('#include "'+str(view/'common/cpu_endian.h')+'"\n#include "'+str(view/'core/net.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='ipv6/ipv6.c';old=subprocess.check_output(a);a[-1]=str(view/'ipv6/ipv6.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define IPV6_SUPPORT ENABLED' in macros and '#define _CPU_BIG_ENDIAN' not in macros
entry=w/'entry.c';body=''
cases=[('::',[0]*8),('::1',[0]*7+[1]),('1::',[1]+[0]*7),('1:2:3:4:5:6:7:8',list(range(1,9))),('ABCD:ef01::2345',[0xabcd,0xef01]+[0]*5+[0x2345]),('1:2:3::7:8',[1,2,3,0,0,0,7,8]),('',None),(':',None),('1:2:3:4:5:6:7',None),('1:2:3:4:5:6:7:8::',None),('1::2::3',None),('10000::',None),('gggg::',None),('::ffff:192.0.2.1',None)]
for i,(text,words) in enumerate(cases):
 body+='{Ipv6Addr addr;\n'
 if words is None:body+='for(unsigned k=0;k<8;k++)addr.w[k]=0xa5a5;\n'
 body+='error_t error=ipv6StringToAddr('+json.dumps(text)+',&addr);\n/*@ assert result_'+str(i)+': error=='+('NO_ERROR' if words is not None else 'ERROR_INVALID_SYNTAX')+'; */\n'
 expected=words if words is not None else [0xa5a5]*8
 body+='/*@ assert words_'+str(i)+': '+' && '.join('addr.w['+str(j)+']=='+str(((x&255)<<8)|(x>>8)) for j,x in enumerate(expected))+'; */\n}\n'
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'ipv6/ipv6.c')+'"\n#include <__fc_builtin.h>\n_Static_assert(sizeof(Ipv6Addr)==16 && sizeof(uint_t)==4,"Reviewed IPv6 layout");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('ipv6/ipv6.c')]=str(view/'ipv6/ipv6.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split' and x!='-inline-stmt-contracts'];a=[str(view/'common/cpu_endian.c') if x.endswith('/Common/cpu_endian.c') else x for x in a];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2]
for flag in ['-wp-model','-wp-alias-vars']:
 if flag in a:i=a.index(flag);del a[i:i+2]
a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='-inline-stmt-contracts'];ev=[str(view/'common/cpu_endian.c') if x.endswith('/Common/cpu_endian.c') else x for x in ev];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
def cpp(x):
 if x.startswith('-cpp-extra-args='):return re.sub(r' -include \S*/models/common_helpers.h','',x)+' -include '+str(view/'profile.h')
 return x
a=[cpp(x) for x in a];ev=[cpp(x) for x in ev]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+(',proofEvaGeneratedEntry' if args.context=='full' else '');c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=180)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
