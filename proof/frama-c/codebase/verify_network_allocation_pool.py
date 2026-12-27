"""Investigate the real heap-backed memPoolAlloc/osAllocMem path in Typed."""
import argparse,pathlib,json,sys,shlex,re,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--context',choices=['full','target'],default='full');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);(view/'common').mkdir();fn='memPoolAlloc';profile=run/'core__net_mem.c';target=profile/fn
spec=r'''/*@
 terminates \true;
 exits \false;
 allocates \result;
 frees \nothing;
 assigns __fc_heap_status,__fc_errno,\result \from size,__fc_heap_status,__fc_errno,indirect:size,indirect:__fc_heap_status;
 ensures \result!=\null ==> \valid((char*)\result+(0 .. size-1));
 ensures \result!=\null ==> \freeable(\result);
 ensures \result!=\null ==> \fresh(\result,size);
*/
'''
for name in ['core/net_mem.c','core/net_mem.h']:
 old=(r/name).read_text();i=old.index('void *'+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "core/net_mem.h"','#include "'+str(view/'core/net_mem.h')+'"');(view/name).write_text(s)
for name in ['os_port_none.c','os_port_none.h']:(view/'common'/name).write_text((r.parent/'Common'/name).read_text())
(view/'profile.h').write_text('#include "'+str(view/'core/net_mem.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/net_mem.c';old=subprocess.check_output(a);a[-1]=str(view/'core/net_mem.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define NET_MEM_POOL_SUPPORT DISABLED' in macros and '#define MEM_TRACE_LEVEL 0' in macros
entry=w/'entry.c';body=''
for size in [0,1,1536]:
 body+='{void *p=memPoolAlloc('+str(size)+');\nif(p!=NULL){\n/*@ assert owned_'+str(size)+r': \freeable(p); */'+'\n'
 if size:body+='((char*)p)[0]=42;((char*)p)['+str(size-1)+']=43;\n/*@ assert written_'+str(size)+': ((char*)p)['+str(size-1)+']==43; */\n'
 body+='free(p);\n}\n}\n'
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'core/net_mem.c')+'"\n#include <stdlib.h>\n_Static_assert(NET_MEM_POOL_SUPPORT==DISABLED,"Heap-backed profile");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net_mem.c')]=str(view/'core/net_mem.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split' and x!='core/net.c' and x!='-inline-stmt-contracts'];a=[str(view/'common/os_port_none.c') if x.endswith('/Common/os_port_none.c') else x for x in a];a[a.index('-inline-calls')+1]='osAllocMem';a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2]
for flag in ['-wp-model','-wp-alias-vars']:
 if flag in a:i=a.index(flag);del a[i:i+2]
a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
if '-wp-no-pruning' in a:a[a.index('-wp-no-pruning')]='-wp-pruning'
a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/net.c' and x!='-inline-stmt-contracts'];ev=[str(view/'common/os_port_none.c') if x.endswith('/Common/os_port_none.c') else x for x in ev];ev[ev.index('-inline-calls')+1]='osAllocMem';ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+('' if args.context=='target' else ',proofEvaGeneratedEntry');c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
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
