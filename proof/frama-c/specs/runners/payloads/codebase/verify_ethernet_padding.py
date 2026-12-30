"""Investigate Ethernet padding with actual descriptor append and guarded no-write paths."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline-tree',type=pathlib.Path);p.add_argument('--mode',choices=['general','values','guarded'],default='general');p.add_argument('--context',choices=['full','target'],default='full');args=p.parse_args();args.implementation='inlined';run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);fn='ethPadFrame';profile=run/'core__ethernet_misc.c';target=profile/fn
short='*length<(ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE)';success='('+short+' && buffer->chunkCount<buffer->maxChunkCount)';idx='buffer->chunkCount';chunk='buffer->chunk['+idx+']';post='buffer->chunk[\\old(buffer->chunkCount)]'
lines=[r' requires \valid_read(length);',r' requires \initialized(length);',' requires '+short+r' ==> \valid_read(&buffer->chunkCount) && \valid_read(&buffer->maxChunkCount);',' requires '+short+r' ==> \initialized(&buffer->chunkCount) && \initialized(&buffer->maxChunkCount);']
if args.mode=='guarded':lines+=[' requires !('+success+');']
else:
 lines+=[' requires '+success+r' ==> \valid(length) && \valid(&buffer->chunkCount);',' requires '+success+r' ==> \valid(&'+chunk+'.address) && \\valid(&'+chunk+'.length) && \\valid(&'+chunk+'.size);']
 for place in ['&buffer->chunkCount','&'+chunk+'.address','&'+chunk+'.length','&'+chunk+'.size']:lines+=[' requires '+success+r' ==> \separated(length,'+place+');']
lines += [r' terminates \true;',r' exits \false;',' behavior sufficient:','  assumes !('+short+');',r'  assigns \result \from indirect:length,indirect:*length;',r'  ensures \result==NO_ERROR;',' behavior full:','  assumes '+short+';','  assumes buffer->chunkCount>=buffer->maxChunkCount;',r'  assigns \result \from indirect:length,indirect:*length,indirect:buffer,indirect:buffer->chunkCount,indirect:buffer->maxChunkCount;',r'  ensures \result==ERROR_FAILURE;']
if args.mode!='guarded':
 indirect='indirect:length,indirect:*length,indirect:buffer,indirect:buffer->chunkCount,indirect:buffer->maxChunkCount'
 lines+=[' behavior padded:','  assumes '+success+';',r'  assigns \result \from '+indirect+';',r'  assigns *length \from *length,'+indirect+';',r'  assigns buffer->chunkCount \from buffer->chunkCount,'+indirect+';',r'  assigns '+chunk+r'.address \from '+indirect+';',r'  assigns '+chunk+r'.length \from *length,'+indirect+';',r'  assigns '+chunk+r'.size \from '+indirect+';',r'  ensures \result==NO_ERROR;','  ensures *length==ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE;',r'  ensures buffer->chunkCount==\old(buffer->chunkCount)+1;','  ensures '+post+r'.length==ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE-\old(*length);','  ensures '+post+'.size==0;',r'  ensures \initialized(length) && \initialized(&buffer->chunkCount);',r'  ensures \initialized(&'+post+'.address) && \\initialized(&'+post+'.length) && \\initialized(&'+post+'.size);']
 if args.mode=='values':
  region='((uint8_t*)'+post+'.address)+(0 .. ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE-\\old(*length)-1)';lines += [r'  ensures \valid_read('+region+');',r'  ensures \initialized('+region+');',r'  ensures \forall integer j; 0<=j<ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE-\old(*length) ==> ((uint8_t*)'+post+'.address)[j]==0;']
lines+=[' complete behaviors;',' disjoint behaviors;'];spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
for name in ['core/ethernet_misc.c','core/ethernet_misc.h']:
 source=(args.baseline_tree.resolve() if args.baseline_tree else r)/name;old=source.read_text();i=old.index('error_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:]
 if name.endswith('.c') and args.mode=='guarded':
  f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']].replace('//Adjust frame length',r'/*@ assert excluded_padding: \false; */'+'\n         //Adjust frame length');s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "core/ethernet_misc.h"','#include "'+str(view/'core/ethernet_misc.h')+'"');(view/name).write_text(s)
for name in ['core/net_mem.c','core/net_mem.h']:
 old=(r/name).read_text();i=old.index('error_t netBufferAppend(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "core/net_mem.h"','#include "'+str(view/'core/net_mem.h')+'"');(view/name).write_text(s)
(view/'profile.h').write_text('#include "'+str(view/'core/net_mem.h')+'"\n#include "core/net.h"\n#include "'+str(view/'core/ethernet_misc.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/ethernet_misc.c';old=subprocess.check_output(a);a[-1]=str(view/'core/ethernet_misc.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()});a.remove('-P');a.insert(1,'-dM');(w/'native-macros.txt').write_text(subprocess.check_output(a,text=True))
entry=w/'entry.c';body=r"""size_t n=Frama_C_unsigned_long_long_interval(60,18446744073709551615ULL);
 error_t error=ethPadFrame(NULL,&n);
 /*@ assert sufficient: error==NO_ERROR && n>=60; */
 const size_t readonlyLength=60;
 error=ethPadFrame(NULL,(size_t*)&readonlyLength);
 /*@ assert readonly_sufficient: error==NO_ERROR && readonlyLength==60; */
 union { NetBuffer buffer;struct { uint_t chunkCount,maxChunkCount;ChunkDesc chunk[2]; } fields; } obj;
 obj.fields.chunkCount=4294967295U;obj.fields.maxChunkCount=0;
 n=Frama_C_interval(0,59);size_t old=n;
 error=ethPadFrame(&obj.buffer,&n);
 /*@ assert full: error==ERROR_FAILURE && n<60 && obj.fields.chunkCount==4294967295U; */
 const size_t readonlyShort=1;
 error=ethPadFrame(&obj.buffer,(size_t*)&readonlyShort);
 /*@ assert readonly_full: error==ERROR_FAILURE && readonlyShort==1; */
"""
if args.mode!='guarded':
 for n in [0,1,59]:
  body+='obj.fields.chunkCount=0;obj.fields.maxChunkCount=4294967295U;n='+str(n)+';\nerror=ethPadFrame(&obj.buffer,&n);\n'
  body+=r'/*@ assert padded_'+str(n)+': error==NO_ERROR && n==60 && obj.fields.chunkCount==1 && obj.fields.chunk[0].length=='+str(60-n)+' && obj.fields.chunk[0].size==0; */\n'
  body+=r'/*@ assert zero_'+str(n)+': ((uint8_t*)obj.fields.chunk[0].address)[0]==0; */\n'
 body+=r'/*@ assert unused: !\initialized(&obj.fields.chunk[1].address); */'+'\n'
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'core/ethernet_misc.c')+'"\n#include <__fc_builtin.h>\n_Static_assert(ETH_MIN_FRAME_SIZE-ETH_CRC_SIZE==60,"Padding threshold");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/ethernet_misc.c')]=str(view/'core/ethernet_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
a[a.index('-then'):a.index('-then')]=[str(view/'core/net_mem.c')];ev[ev.index('-main'):ev.index('-main')]=[str(view/'core/net_mem.c')]
if args.implementation=='inlined':a[a.index('-then'):a.index('-then')]=['-inline-calls','netBufferAppend'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls','netBufferAppend']
extra={(args.baseline_tree.resolve() if args.baseline_tree else r)/name for name in ['core/ethernet_misc.c','core/ethernet_misc.h']}|{wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+('' if args.context=='target' else ',proofEvaGeneratedEntry');c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 jobs=[('eva',ev),('independent',a)]
 if args.implementation=='modular':
  h=list(a);h[h.index('-wp-fct')+1]='netBufferAppend';h[h.index('-rte-initialized')+1]='netBufferAppend';h[h.index('-wp-report-json')+1]=str(w/'helper/report.json');h[h.index('-wp-session')+1]=str(w/'helper/session');jobs.append(('helper',h))
 jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'netBufferAppend','proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
