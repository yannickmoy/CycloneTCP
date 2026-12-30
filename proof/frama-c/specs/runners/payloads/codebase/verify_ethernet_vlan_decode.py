"""Investigate VLAN tag decoding, guarded short inputs and output aliasing."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline-tree',type=pathlib.Path);p.add_argument('--implementation',choices=['modular','inlined'],default='inlined');p.add_argument('--mode',choices=['general','separate-frame','short'],default='general');p.add_argument('--context',choices=['full','target'],default='full');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);(view/'common').mkdir();fn='ethDecodeVlanTag';profile=run/'core__ethernet_misc.c';target=profile/fn
lines=[]
if args.mode=='short':lines+=[' requires length<sizeof(VlanTag);']
else:
 lines += [r' requires length>=sizeof(VlanTag) ==> \valid_read(frame+(0 .. sizeof(VlanTag)-1));',r' requires length>=sizeof(VlanTag) ==> \initialized(frame+(0 .. sizeof(VlanTag)-1));',r' requires length>=sizeof(VlanTag) ==> \valid(vlanId) && \valid(type);']
 if args.mode=='separate-frame':lines += [r' requires length>=sizeof(VlanTag) ==> \separated(vlanId,frame+(0 .. sizeof(VlanTag)-1));',r' requires length>=sizeof(VlanTag) ==> \separated(type,frame+(0 .. sizeof(VlanTag)-1));',r' requires length>=sizeof(VlanTag) ==> (vlanId==type || \separated(vlanId,type));']
lines += [r' terminates \true;',r' exits \false;',' behavior short_frame:','  assumes length<sizeof(VlanTag);',r'  assigns \result \from indirect:length;',r'  ensures \result==ERROR_INVALID_LENGTH;']
if args.mode!='short':
 lines += [' behavior decoded:','  assumes length>=sizeof(VlanTag);',r'  assigns \result \from indirect:length;',r'  assigns *vlanId,*type \from frame[0 .. sizeof(VlanTag)-1],indirect:length,indirect:frame,indirect:vlanId,indirect:type;',r'  ensures \result==NO_ERROR;',r'  ensures \initialized(vlanId) && \initialized(type);']
 if args.mode=='separate-frame':lines += [r'  ensures *type==256*(integer)\old(frame[2])+\old(frame[3]);',r'  ensures vlanId!=type ==> *vlanId==(256*(integer)\old(frame[0])+\old(frame[1]))%4096;']
lines += [' complete behaviors;',' disjoint behaviors;'];spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
for name in ['core/ethernet_misc.c','core/ethernet_misc.h']:
 source=(args.baseline_tree.resolve() if args.baseline_tree else r)/name;old=source.read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:]
 if name.endswith('.c') and args.mode=='short':
  import inventory
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']].replace('//Point to the VLAN tag',r'/*@ assert excluded_decode: \false; */'+'\n   //Point to the VLAN tag');s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "core/ethernet_misc.h"','#include "'+str(view/'core/ethernet_misc.h')+'"');(view/name).write_text(s)
for name in ['cpu_endian.c','cpu_endian.h']:
 old=(r.parent/'Common'/name).read_text();s=old
 if args.implementation=='inlined':
  i=s.index('uint16_t swapInt16(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "cpu_endian.h"','#include "'+str(view/'common/cpu_endian.h')+'"');(view/'common'/name).write_text(s)
(view/'profile.h').write_text('#include "'+str(view/'common/cpu_endian.h')+'"\n#include "core/net.h"\n#include "'+str(view/'core/ethernet_misc.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/ethernet_misc.c';old=subprocess.check_output(a);a[-1]=str(view/'core/ethernet_misc.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define ETH_SUPPORT ENABLED' in macros and '#define _CPU_BIG_ENDIAN' not in macros
entry=w/'entry.c';body=r"""size_t shortLength=Frama_C_interval(0,3);
 error_t error=ethDecodeVlanTag(NULL,shortLength,NULL,NULL);
 /*@ assert short_null: error==ERROR_INVALID_LENGTH; */
 uint16_t vid,protocol;
 error=ethDecodeVlanTag(NULL,0,&vid,&protocol);
 /*@ assert unwritten: !\initialized(&vid) && !\initialized(&protocol); */
"""
if args.mode!='short':body+=r"""uint8_t frame[8];frame[0]=0xab;frame[1]=0xcd;frame[2]=0x86;frame[3]=0xdd;
 error=ethDecodeVlanTag(frame,4,&vid,&protocol);
 /*@ assert decoded: error==NO_ERROR && vid==0xbcd && protocol==0x86dd; */
 /*@ assert unused_tail: !\initialized(&frame[4]); */
 error=ethDecodeVlanTag(frame,18446744073709551615ULL,&vid,&protocol);
 /*@ assert large_length: error==NO_ERROR && vid==0xbcd && protocol==0x86dd; */
 /*@ assert frame_preserved: frame[0]==0xab && frame[1]==0xcd && frame[2]==0x86 && frame[3]==0xdd; */
 error=ethDecodeVlanTag(frame,4,&vid,&vid);
 /*@ assert same_output: error==NO_ERROR && vid==0x86dd; */
"""
if args.mode=='general':body+=r"""union { VlanTag tag;uint16_t words[2];uint8_t bytes[4]; } overlap;
 overlap.words[0]=0xcdab;overlap.words[1]=0xdd86;
 error=ethDecodeVlanTag(overlap.bytes,4,&overlap.words[1],&protocol);
 /*@ assert ordered_alias: error==NO_ERROR && overlap.words[1]==0xbcd && protocol==0xcd0b; */
"""
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'core/ethernet_misc.c')+'"\n#include <__fc_builtin.h>\n_Static_assert(sizeof(VlanTag)==4,"Four-byte packed tag");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/ethernet_misc.c')]=str(view/'core/ethernet_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
a[a.index('-then'):a.index('-then')]=[str(view/'common/cpu_endian.c')];ev[ev.index('-main'):ev.index('-main')]=[str(view/'common/cpu_endian.c')]
if args.implementation=='inlined':a[a.index('-then'):a.index('-then')]=['-inline-calls','swapInt16'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls','swapInt16']
extra={(args.baseline_tree.resolve() if args.baseline_tree else r)/name for name in ['core/ethernet_misc.c','core/ethernet_misc.h']}|{wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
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
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'swapInt16','proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
