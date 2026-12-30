"""Investigate MAC/EUI-64 formatting and owned-output scopes using the installed variadic model."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--kind',choices=['mac','eui64'],required=True);p.add_argument('--mode',choices=['general','owned','owned-values'],default='general');p.add_argument('--context',choices=['full','target'],default='full');args=p.parse_args();args.implementation='none';run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);count=6 if args.kind=='mac' else 8;typ='MacAddr' if count==6 else 'Eui64';arg='macAddr' if count==6 else 'eui64';fn='macAddrToString' if count==6 else 'eui64AddrToString';profile=run/'core__ethernet.c';target=profile/fn;size=count*3
lines=[r' requires \valid_read('+arg+'->b+(0 .. '+str(count-1)+'));',r' requires \initialized('+arg+'->b+(0 .. '+str(count-1)+'));',r' requires str!=\null ==> \valid(str+(0 .. '+str(size-1)+'));']
if args.mode!='general':lines += [r' requires str!=\null;']
lines += [r' terminates \true;',r' exits \false;']
posts=[r' ensures \valid(\result+(0 .. '+str(size-1)+'));',r' ensures \initialized(\result+(0 .. '+str(size-1)+'));',r' ensures \result['+str(size-1)+']==0;']
if args.mode=='general':
 lines+=[' behavior internal:',r'  assumes str==\null;','  //No bounded frame specified for private static storage.']+posts+[' behavior provided:',r'  assumes str!=\null;']
lines += [r' assigns \result \from str,indirect:str;',r' assigns str[0 .. '+str(size-1)+r'] \from '+arg+'->b[0 .. '+str(count-1)+'],indirect:'+arg+',indirect:str;',r' ensures \result==str;']+posts
if args.mode=='owned-values':
 lines += [r' ensures \forall integer j;0<=j<'+str(count)+r' ==> str[3*j]==networkHexNibble(\old('+arg+r'->b[j])/16) && str[3*j+1]==networkHexNibble(\old('+arg+r'->b[j])%16);',r' ensures \forall integer j;0<=j<'+str(count-1)+r' ==> str[3*j+2]==45;']
if args.mode=='general':lines+=[' complete behaviors;',' disjoint behaviors;']
spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
for name in ['core/ethernet.c','core/ethernet.h']:
 old=(r/name).read_text();i=old.index('char_t *'+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:]
 if name.endswith('.c') and args.mode!='general':
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']].replace('str = buffer;',r'/*@ assert excluded_static_buffer: \false; */'+'\n      str = buffer;');s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "core/ethernet.h"','#include "'+str(view/'core/ethernet.h')+'"');(view/name).write_text(s)
(view/'core/net_misc.h').write_text((r/'core/net_misc.h').read_text().replace('#include "core/ethernet.h"','#include "'+str(view/'core/ethernet.h')+'"'))
(view/'core/net.h').write_text((r/'core/net.h').read_text().replace('#include "core/net_misc.h"','#include "'+str(view/'core/net_misc.h')+'"').replace('#include "core/ethernet.h"','#include "'+str(view/'core/ethernet.h')+'"'))
(view/'profile.h').write_text('/*@ logic integer networkHexNibble(integer n) = n<10?48+n:55+n; */\n#include "'+str(view/'core/net.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/ethernet.c';old=subprocess.check_output(a);a[-1]=str(view/'core/ethernet.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');(w/'native-macros.txt').write_text(subprocess.check_output(a,text=True))
entry=w/'entry.c';body=typ+' address;char output['+str(size+2)+'];\n'
for j in range(count):body+='address.b['+str(j)+']='+str([0,1,15,16,171,255,128,42][j])+';\n'
body+='output['+str(size)+']=42;output['+str(size+1)+']=43;\nchar *result='+fn+'(&address,output);\n'
body+=r'/*@ assert owned_result: result==output; */'+'\n'+r'/*@ assert formatted: output[0]==48 && output[1]==48 && output[2]==45 && output['+str(size-1)+']==0; */\n'+r'/*@ assert tail: output['+str(size)+']==42 && output['+str(size+1)+']==43; */\n'
body+='union { '+typ+' address;char bytes['+str(size+2)+']; } overlap;\n'
for j in range(count):body+='overlap.address.b['+str(j)+']=171;\n'
body+='result='+fn+'(&overlap.address,overlap.bytes+1);\n/*@ assert overlap_result: result==overlap.bytes+1; */\n/*@ assert overlap_value: overlap.bytes[1]==65 && overlap.bytes[2]==66 && overlap.bytes['+str(size)+']==0; */\n'
if args.mode=='general':
 body+='result='+fn+'(&address,NULL);\n/*@ assert internal: result!=\\null && result[0]==48 && result['+str(size-1)+']==0; */\nchar *previous=result;address.b[0]=255;result='+fn+'(&address,NULL);\n/*@ assert reused: result==previous && previous[0]==70 && previous[1]==70; */\n'
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'core/ethernet.c')+'"\n#include <__fc_builtin.h>\n_Static_assert(sizeof('+typ+')=='+str(count)+',"Packed address size");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/ethernet.c')]=str(view/'core/ethernet.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={r/name for name in ['core/ethernet.c','core/ethernet.h']}|{wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+('' if args.context=='target' else ',proofEvaGeneratedEntry');c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 jobs=[('eva',ev),('independent',a)]
 if args.implementation=='modular':
  h=list(a);h[h.index('-wp-fct')+1]='swapInt16';h[h.index('-rte-initialized')+1]='swapInt16';h[h.index('-wp-report-json')+1]=str(w/'helper/report.json');h[h.index('-wp-session')+1]=str(w/'helper/session');jobs.append(('helper',h))
 jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
