"""Investigate real buffer allocation and wrapper bodies using Typed."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--function',choices=['netBufferAlloc','ethAllocBuffer','ipAllocBuffer'],required=True);p.add_argument('--mode',choices=['general','small'],default='general');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);(view/'common').mkdir();fn=args.function;source={'netBufferAlloc':'net_mem','ethAllocBuffer':'ethernet','ipAllocBuffer':'ip'}[fn];profile=run/('core__'+source+'.c');target=profile/fn;overhead={'netBufferAlloc':0,'ethAllocBuffer':26,'ipAllocBuffer':74}[fn]
lines=[]
if overhead:lines += [r' requires \valid(offset);',' requires length <= SIZE_MAX-'+str(overhead)+';']
if args.mode=='small':lines+=[' requires length <= '+str(1384-overhead)+';']
lines += [r' terminates \true;',r' exits \false;',r' assigns __fc_heap_status,__fc_errno,\result'+(',*offset' if overhead else '')+';',r' ensures \result!=\null ==> \valid(\result);',r' ensures \result!=\null ==> \initialized(&\result->chunkCount) && \initialized(&\result->maxChunkCount);',r' ensures \result!=\null ==> \result->maxChunkCount==9;',r' ensures \result!=\null ==> \result->chunkCount<=9;']
if overhead:lines += [r' ensures \result!=\null ==> *offset=='+str(overhead)+';']
spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
functions={'memPoolAlloc':'void *','memPoolFree':'void ','netBufferAlloc':'NetBuffer *','netBufferFree':'void ','netBufferSetLength':'error_t ','ethAllocBuffer':'NetBuffer *','ipAllocBuffer':'NetBuffer *'}
files=['core/'+n+e for n in ['net_mem','ethernet','ip'] for e in ['.c','.h']]+['core/net.h','core/net_misc.h']
for name in files:
 old=(r/name).read_text();s=old
 for f,ret in functions.items():
  needle=ret+f+'('
  if needle not in s:continue
  i=s.index(needle);a=s.rfind('/*@',0,i)
  if a>=0:
   z=s.index('*/',a)+2
   if not s[z:i].strip():s=s[:a]+(spec if f==fn else '')+s[i:]
 s=s.replace(r'\at(buffer->maxChunkCount, Pre)',r'buffer->maxChunkCount')
 if name=='core/net_mem.c' and args.mode=='small':
  f=next(x for x in inventory.definitions(s) if x['name']=='netBufferSetLength');body=s[f['body_start']:f['end']]
  body=body.replace('loop invariant 0 <= i <= chunkCount;',r'''loop invariant 0 <= i <= chunkCount;
      loop invariant chunkCount <= 1;
      loop invariant i < chunkCount ==> buffer->chunk[i].size==0;''')
  body=body.replace('for(i = 0; i < chunkCount && length > 0; i++)','for(i = 0; i < chunkCount && length > 0; i++)')
  start=body.index('loop invariant 0 <= i <= chunkCount;');body=body[:start]+r'''loop invariant length>0 ==> chunkCount==1 && i==0 && buffer->chunk[0].length>=length;
      loop invariant i==0 || length==0;
      '''+body[start:]
  body=body.replace('//Add as many chunks as necessary',r'/*@ assert small_no_growth: \false; */'+'\n      //Add as many chunks as necessary')
  s=s[:f['body_start']]+body+s[f['end']:]
  s=s.replace('error = netBufferSetLength(buffer, length);','error = netBufferSetLength(buffer, length);\n   /*@ assert small_resize_success: error==NO_ERROR; */')
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for header in files:
  if header.endswith('.h'):s=s.replace('#include "'+header+'"','#include "'+str(view/header)+'"')
 (view/name).write_text(s)
for name in ['os_port_none.c','os_port_none.h']:(view/'common'/name).write_text((r.parent/'Common'/name).read_text())
(view/'profile.h').write_text('#include "'+str(view/'core/net_mem.h')+'"\n#include "'+str(view/'core/net.h')+'"\n')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];checks={}
for name in ['core/net_mem.c','core/ethernet.c','core/ip.c']:
 a[-1]=name;old=subprocess.check_output(a);a[-1]=str(view/name);new=subprocess.check_output(a);assert old==new;checks[name]=hashlib.sha256(new).hexdigest()
v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':checks})
entry=w/'entry.c';body=''
for n in [0,1,1384-overhead]+([] if args.mode=='small' else [1385,13672,13673]):
 body+='{size_t offset=123; NetBuffer *p='+fn+'('+str(n)+(',&offset' if overhead else '')+');\nif(p!=NULL){\n/*@ assert shape_'+str(n)+': p->maxChunkCount==9 && p->chunkCount<=9; */\n'
 if overhead:body+='/*@ assert offset_'+str(n)+': offset=='+str(overhead)+'; */\n'
 body+='netBufferFree(p);\n}\n}\n'
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/('core/'+source+'.c'))+'"\n#include <stdlib.h>\n_Static_assert(NET_MEM_POOL_SUPPORT==DISABLED && NET_MEM_POOL_BUFFER_SIZE==1536 && IPV4_SUPPORT==ENABLED && IPV6_SUPPORT==ENABLED && ETH_SUPPORT==ENABLED && ETH_VLAN_SUPPORT==ENABLED && ETH_VMAN_SUPPORT==ENABLED && ETH_PORT_TAGGING_SUPPORT==ENABLED && IPV4_IPSEC_SUPPORT==DISABLED && ETH_PORT_TAG_SIZE==4 && sizeof(size_t)==8 && sizeof(NetBuffer)==8 && sizeof(ChunkDesc)==16,"Reviewed profile");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/'+source+'.c')]=str(view/('core/'+source+'.c'));a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split' and x!='-inline-stmt-contracts'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='-inline-stmt-contracts'];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
units=[str(view/('core/'+s+'.c')) for s in ['net_mem','ethernet','ip'] if s!=source]+[str(view/'common/os_port_none.c')];inline=','.join([f for f in functions if f!=fn]+['osAllocMem','osFreeMem']);extra_args=units+['-inline-calls',inline];a[a.index('-then'):a.index('-then')]=extra_args;ev[ev.index('-main'):ev.index('-main')]=extra_args
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 for mode,cmd in [('eva',ev),('independent',a),('combined',ev+['-then']+c)]:
  try:v.command_run(cmd,w/mode,timeout=600)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
