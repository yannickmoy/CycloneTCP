'''Check zero-length clearing of multipart descriptors backed by borrowed storage.'''
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','borrowed'],required=True);p.add_argument('--context',choices=['mixed','empty','single'],default='mixed');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';view.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;functions=['netBufferSetLength'];checked=args.scope=='borrowed'
spec=r'''/*@
 requires length==0;
 requires \valid(&buffer->chunkCount);
 requires \initialized(&buffer->chunkCount);
 requires \valid(buffer->chunk + (0 .. buffer->chunkCount-1));
 requires \forall integer k; 0<=k<buffer->chunkCount ==> \initialized(&buffer->chunk[k].size);
 requires \forall integer k; 0<=k<buffer->chunkCount ==> buffer->chunk[k].size==0;
 terminates \true;
 exits \false;
 assigns \result,buffer->chunkCount,buffer->chunk[0 .. buffer->chunkCount-1].address,buffer->chunk[0 .. buffer->chunkCount-1].length,buffer->chunk[0 .. buffer->chunkCount-1].size \from buffer->chunkCount,buffer->chunk[0 .. buffer->chunkCount-1].size,length,indirect:buffer,indirect:buffer->chunkCount,indirect:buffer->chunk[0 .. buffer->chunkCount-1].size,indirect:length;
 ensures \result==NO_ERROR;
 ensures buffer->chunkCount==0;
 ensures \initialized(&buffer->chunkCount);
 ensures \forall integer k; 0<=k<\old(buffer->chunkCount) ==> buffer->chunk[k].address==\null && buffer->chunk[k].length==0 && buffer->chunk[k].size==0;
 ensures \forall integer k; 0<=k<\old(buffer->chunkCount) ==> \initialized(&buffer->chunk[k].address) && \initialized(&buffer->chunk[k].length) && \initialized(&buffer->chunk[k].size);
*/'''
for file in ['net_mem.c','net_mem.h']:
 old=(r/'core'/file).read_text();s=old
 if checked:
  i=s.index('error_t netBufferSetLength(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
  if file.endswith('.c'):
   i=s.index('error_t netBufferSetLength(');end=s.index('\n/**',i);body=s[i:end];body=re.sub(r'/\*@.*?\*/','',body,flags=re.S)
   k=body.index('   for(i = 0;');body=body[:k]+r'''   /*@ loop invariant length==0 && i==0; loop assigns i,length,chunk; loop variant 0; */
'''+body[k:];k=body.index('{',body.index('   for(i = 0;'))+1;body=body[:k]+'\n'+r'      /*@ assert scope_zero_length: \false; */'+body[k:]
   k=body.index('      while(i < chunkCount)');body=body[:k]+r'''      /*@
         loop invariant bounds: 0<=i<=chunkCount;
         loop invariant original_count: chunkCount==\at(buffer->chunkCount,Pre);
         loop invariant header_cleared: buffer->chunkCount==0;
         loop invariant no_length: length==0;
         loop invariant suffix_sizes: \forall integer k; i<=k<chunkCount ==> buffer->chunk[k].size==0;
         loop invariant suffix_initialized: \forall integer k; i<=k<chunkCount ==> \initialized(&buffer->chunk[k].size);
         loop invariant prefix_cleared: \forall integer k; 0<=k<i ==> buffer->chunk[k].address==\null && buffer->chunk[k].length==0 && buffer->chunk[k].size==0;
         loop invariant prefix_initialized: \forall integer k; 0<=k<i ==> \initialized(&buffer->chunk[k].address) && \initialized(&buffer->chunk[k].length) && \initialized(&buffer->chunk[k].size);
         loop assigns i,chunk,buffer->chunk[0 .. chunkCount-1].address,buffer->chunk[0 .. chunkCount-1].length,buffer->chunk[0 .. chunkCount-1].size;
         loop variant chunkCount-i;
      */
'''+body[k:];k=body.index('{',body.index('         if(chunk->size > 0)'))+1;body=body[:k]+'\n'+r'            /*@ assert scope_borrowed: \false; */'+body[k:]
   k=body.index('      while(i < buffer->maxChunkCount');body=body[:k]+r'''      /*@ assert scope_no_growth: \false; */
      /*@ loop assigns i,length,chunk; loop variant 0; */
'''+body[k:];s=s[:i]+body+s[end:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/net_mem.h"','#include "'+str(view/'net_mem.h')+'"')
 (view/file).write_text(s)
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/net_mem.c';old=subprocess.check_output(a);a[-1]=str(view/'net_mem.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native-preprocessing.json',{'identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=r'''NetBuffer empty;empty.chunkCount=0;error_t error=netBufferSetLength(&empty,0);
 /*@ assert empty_result: error==NO_ERROR; */
 /*@ assert empty_count: empty.chunkCount==0; */
 /*@ assert unused_capacity: !\initialized(&empty.maxChunkCount); */
 NetBuffer *buf=malloc(sizeof(NetBuffer)+4*sizeof(ChunkDesc));
 if(buf!=NULL){
 buf->chunkCount=4;
 buf->chunk[0].size=0;buf->chunk[1].size=0;buf->chunk[2].size=0;buf->chunk[3].size=0;
 error=netBufferSetLength(buf,0);
 /*@ assert clear_result: error==NO_ERROR; */
 /*@ assert clear_count: buf->chunkCount==0; */
 /*@ assert cleared: \forall integer k; 0<=k<4 ==> buf->chunk[k].address==\null && buf->chunk[k].length==0 && buf->chunk[k].size==0; */
 /*@ assert written: \forall integer k; 0<=k<4 ==> \initialized(&buf->chunk[k].address) && \initialized(&buf->chunk[k].length) && \initialized(&buf->chunk[k].size); */
 /*@ assert capacity_still_unused: !\initialized(&buf->maxChunkCount); */
 free(buf);
 }
 /*@ assert deliberately_false: \false; */
''';body=body if args.context!='empty' else body[:body.index(' NetBuffer *buf=')]+r' /*@ assert deliberately_false: \false; */';body=body.replace('buf->chunkCount=4;','buf->chunkCount=1;').replace('0<=k<4','0<=k<1') if args.context=='single' else body;entry.write_text('#include "'+str(view/'net_mem.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\n#include <stdlib.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'net_mem.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')];selected=','.join(functions)
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=selected
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5' if checked else 'qed';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=selected
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'net_mem.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'net_mem.h') if x.startswith('-cpp-extra-args=') else x for x in ev];extra={pathlib.Path(__file__),entry,wp_src,eva_src,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if checked:
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=selected+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c));c=list(c);c[c.index('-wp-fct')+1]=selected;c[c.index('-wp-report-json')+1]=str(w/'target-only/report.json');c[c.index('-wp-session')+1]=str(w/'target-only/session');c[c.index('-report-csv')+1]=str(w/'target-only/properties.csv');jobs.append(('target-only',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in functions+['proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),collections.Counter(x['function'] for x in g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
