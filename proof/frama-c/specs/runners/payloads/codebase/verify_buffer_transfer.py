'''Investigate multipart read/write loops with exact no-copy prefix bounds.'''
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','no-copy'],required=True);p.add_argument('--context',choices=['mixed','empty'],default='mixed');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';view.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;functions=['netBufferWrite','netBufferRead'];checked=args.scope=='no-copy'
def replace_spec(s,fn,spec):
 i=s.index('size_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();return s[:start]+spec+'\n'+s[i:]
specs={}
for fn in functions:
 obj='dest' if fn=='netBufferWrite' else 'src';off=obj+'Offset'
 specs[fn]=r'/*@'+('\n'+r' requires \valid_read(&'+obj+'->chunkCount);')+('\n'+r' requires \initialized(&'+obj+'->chunkCount);')+('\n'+r' requires length>0 ==> \valid_read('+obj+'->chunk + (0 .. '+obj+'->chunkCount-1));')+('\n'+r' requires length>0 ==> (\forall integer k; 0<=k<'+obj+r'->chunkCount ==> \initialized(&'+obj+'->chunk[k].length));')+('\n'+r' requires length>0 && '+obj+r'->chunkCount>0 ==> (\forall integer k; 0<=k<='+obj+'->chunkCount ==> netBufferLengthSum(&'+obj+'->chunk[0],k)<='+off+');')+r'''
 terminates \true;
 exits \false;
 assigns \result \from '''+obj+'->chunkCount,'+obj+'->chunk[0 .. (length>0?'+obj+'->chunkCount:0)-1].length,'+off+',length,indirect:'+obj+',indirect:'+obj+'->chunkCount,indirect:'+obj+'->chunk[0 .. (length>0?'+obj+'->chunkCount:0)-1].length,indirect:'+off+r''',indirect:length;
 ensures \result==0;
*/'''
for file in ['net_mem.c','net_mem.h']:
 old=(r/'core'/file).read_text();s=old
 if checked:
  for fn in functions:
   s=replace_spec(s,fn,specs[fn])
   if file.endswith('.c'):
    obj='dest' if fn=='netBufferWrite' else 'src';off=obj+'Offset';i=s.index('size_t '+fn+'(');k=s.index('   for(i = 0;',i)
    ann='   /*@\n      loop invariant bounds: 0<=i<='+obj+'->chunkCount;\n      loop invariant empty_result: totalLength==0;\n      loop invariant progress: length>0 ==> '+off+'+netBufferLengthSum(&'+obj+'->chunk[0],i)==\\at('+off+',Pre);\n      loop assigns i,'+off+',totalLength,n,p,'+('src' if obj=='dest' else 'dest')+';\n      loop variant '+obj+'->chunkCount-i;\n   */\n';s=s[:k]+ann+s[k:];k=s.index('      if('+off+' < ',i);hints='      /*@ assert prefix_step: netBufferLengthSum(&'+obj+'->chunk[0],i+1)==netBufferLengthSum(&'+obj+'->chunk[0],i)+'+obj+'->chunk[i].length; */\n      /*@ assert prefix_bound: netBufferLengthSum(&'+obj+'->chunk[0],i+1)<=\\at('+off+',Pre); */\n';s=s[:k]+hints+s[k:];k=s.index('{',s.index('      if('+off+' < ',i))+1;s=s[:k]+'\n'+r'         /*@ assert scope_no_copy: \false; */'+s[k:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/net_mem.h"','#include "'+str(view/'net_mem.h')+'"')
 (view/file).write_text(s)
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/net_mem.c';old=subprocess.check_output(a);a[-1]=str(view/'net_mem.c');new=subprocess.check_output(a);assert old==new;v.write_json(w/'native-preprocessing.json',{'identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=r'''NetBuffer empty;empty.chunkCount=0;size_t length=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX),offset=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 size_t n=netBufferWrite(&empty,offset,NULL,length);
 /*@ assert empty_write: n==0; */
 n=netBufferRead(NULL,&empty,offset,length);
 /*@ assert empty_read: n==0; */
 /*@ assert unused_capacity: !\initialized(&empty.maxChunkCount); */
 NetBuffer partial;partial.chunkCount=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 n=netBufferWrite(&partial,offset,NULL,0);
 /*@ assert zero_write: n==0; */
 n=netBufferRead(NULL,&partial,offset,0);
 /*@ assert zero_read: n==0; */
 NetBuffer *buf=malloc(sizeof(NetBuffer)+4*sizeof(ChunkDesc));
 if(buf!=NULL){
 buf->chunkCount=4;
 buf->chunk[0].length=(uint16_t)Frama_C_interval(0,65535);buf->chunk[1].length=(uint16_t)Frama_C_interval(0,65535);buf->chunk[2].length=(uint16_t)Frama_C_interval(0,65535);buf->chunk[3].length=(uint16_t)Frama_C_interval(0,65535);
 size_t total=(size_t)buf->chunk[0].length+buf->chunk[1].length+buf->chunk[2].length+buf->chunk[3].length;
 n=netBufferWrite(buf,SIZE_MAX,NULL,length);
 /*@ assert past_write: n==0; */
 n=netBufferRead(NULL,buf,SIZE_MAX,length);
 /*@ assert past_read: n==0; */
 /*@ assert count_preserved: buf->chunkCount==4; */
 /*@ assert unused_payload: !\initialized(&buf->chunk[0].address); */
 free(buf);
 }
 /*@ assert deliberately_false: \false; */
''';body=body if args.context=='mixed' else body[:body.index(' NetBuffer *buf=')]+r' /*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'net_mem.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\n#include <stdlib.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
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
