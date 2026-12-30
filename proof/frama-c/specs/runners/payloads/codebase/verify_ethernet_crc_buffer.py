"""Investigate multipart Ethernet CRC safety, finite traversal and empty-input behavior."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline-tree',type=pathlib.Path);p.add_argument('--mode',choices=['general','empty','no-data'],default='general');p.add_argument('--entry',choices=['mixed','empty'],default='mixed');p.add_argument('--context',choices=['full','target'],default='full');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);fn='ethCalcCrcEx';profile=run/'core__ethernet_misc.c';target=profile/fn;data=r'{ ((uint8_t*)buffer->chunk[a].address)[j] | integer a,j; 0<=a<buffer->chunkCount && 0<=j<buffer->chunk[a].length }'
lines=[r' requires \valid_read(&buffer->chunkCount);',r' requires \initialized(&buffer->chunkCount);',r' requires length>0 ==> (\forall integer a; 0<=a<buffer->chunkCount ==> \valid_read(&buffer->chunk[a].length));',r' requires length>0 ==> (\forall integer a; 0<=a<buffer->chunkCount ==> \initialized(&buffer->chunk[a].length));',r' requires length>0 ==> (\forall integer a; 0<=a<buffer->chunkCount && buffer->chunk[a].length>0 ==> \valid_read(&buffer->chunk[a].address));',r' requires length>0 ==> (\forall integer a; 0<=a<buffer->chunkCount && buffer->chunk[a].length>0 ==> \initialized(&buffer->chunk[a].address));',r' requires length>0 ==> (\forall integer a; 0<=a<buffer->chunkCount && buffer->chunk[a].length>0 ==> \object_pointer((char*)buffer->chunk[a].address));',r' requires length>0 ==> (\forall integer a; 0<=a<buffer->chunkCount && buffer->chunk[a].length>0 ==> \valid_read((uint8_t*)buffer->chunk[a].address+(0 .. buffer->chunk[a].length-1)));',r' requires length>0 ==> (\forall integer a; 0<=a<buffer->chunkCount && buffer->chunk[a].length>0 ==> \initialized((uint8_t*)buffer->chunk[a].address+(0 .. buffer->chunk[a].length-1)));',r' terminates \true;',r' exits \false;',' behavior empty:','  assumes length==0 || buffer->chunkCount==0;',r'  assigns \result \from indirect:buffer,indirect:length,indirect:buffer->chunkCount;',r'  ensures \result==0;',' behavior data:','  assumes length>0 && buffer->chunkCount>0;',r'  assigns \result \from buffer->chunkCount,buffer->chunk[0 .. buffer->chunkCount-1].length,buffer->chunk[0 .. buffer->chunkCount-1].address,'+data+r',indirect:buffer,indirect:offset,indirect:length,indirect:buffer->chunkCount,indirect:buffer->chunk[0 .. buffer->chunkCount-1].length,indirect:buffer->chunk[0 .. buffer->chunkCount-1].address,indirect:'+data+';',' complete behaviors;',' disjoint behaviors;'];
if args.mode=='empty':lines=[r' requires \valid_read(&buffer->chunkCount);',r' requires \initialized(&buffer->chunkCount);',' requires length==0 || buffer->chunkCount==0;',r' terminates \true;',r' exits \false;',r' assigns \result \from indirect:buffer,indirect:length,indirect:buffer->chunkCount;',r' ensures \result==0;']
if args.mode=='no-data':
 lines=[r' requires \valid_read(&buffer->chunkCount);',r' requires \initialized(&buffer->chunkCount);',r' requires length>0 ==> (\forall integer a; 0<=a<buffer->chunkCount ==> \valid_read(&buffer->chunk[a].length));',r' requires length>0 ==> (\forall integer a; 0<=a<buffer->chunkCount ==> \initialized(&buffer->chunk[a].length));',r' requires length>0 && buffer->chunkCount>0 ==> (\forall integer a; 0<=a<=buffer->chunkCount ==> netBufferLengthSum(&buffer->chunk[0],a)<=offset);',r' terminates \true;',r' exits \false;',r' ensures \result==0;',' behavior empty:','  assumes length==0 || buffer->chunkCount==0;',r'  assigns \result \from indirect:buffer,indirect:length,indirect:buffer->chunkCount;',' behavior skipped:','  assumes length>0 && buffer->chunkCount>0;',r'  assigns \result \from indirect:buffer,indirect:length,indirect:offset,indirect:buffer->chunkCount,indirect:buffer->chunk[0 .. buffer->chunkCount-1].length;',' complete behaviors;',' disjoint behaviors;']
spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
outer=r'''/*@
 loop invariant outer_bounds: 0<=i<=buffer->chunkCount;
 loop invariant remaining: 0<=length<=\at(length,Pre) && 0<=offset<=\at(offset,Pre);
 loop invariant empty_crc: (\at(length,Pre)==0 || buffer->chunkCount==0) ==> crc==4294967295U;
 loop invariant outer_initialized: \initialized(&i) && \initialized(&crc) && \initialized(&offset) && \initialized(&length);
 loop assigns i,n,crc,p,k,offset,length;
 loop variant buffer->chunkCount-i;
*/
   '''
inner=r'''/*@
 loop invariant byte_bounds: 0<=n<=65535;
 loop invariant byte_readable: \valid_read(p+(0 .. n-1));
 loop invariant byte_initialized: \initialized(p+(0 .. n-1));
 loop invariant pointer_value: n>0 ==> \object_pointer(p);
 loop invariant byte_locals: \initialized(&n) && \initialized(&p) && \initialized(&crc);
 loop assigns n,p,crc,k;
 loop variant n;
*/
         '''
bits=r'''/*@
 loop invariant bit_bounds: 0<=k<=8;
 loop invariant bit_locals: \initialized(&k) && \initialized(&crc);
 loop assigns k,crc;
 loop variant 8-k;
*/
            '''
if args.mode=='no-data':
 outer=outer.replace(r'loop invariant empty_crc: (\at(length,Pre)==0 || buffer->chunkCount==0) ==> crc==4294967295U;',r'loop invariant empty_crc: crc==4294967295U;').replace(r'loop invariant remaining: 0<=length<=\at(length,Pre) && 0<=offset<=\at(offset,Pre);',r'loop invariant remaining: length==\at(length,Pre) && 0<=offset<=\at(offset,Pre);'+'\n '+r'loop invariant skipped_prefix: length>0 ==> offset+netBufferLengthSum(&buffer->chunk[0],i)==\at(offset,Pre);')
for name in ['core/ethernet_misc.c','core/ethernet_misc.h']:
 source=(args.baseline_tree.resolve() if args.baseline_tree else r)/name;old=source.read_text();i=old.index('uint32_t '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];
 if name.endswith('.c'):
  start=s.index('uint32_t '+fn+'(');end=s.index('\n}\n',start)+3;body=s[start:end];body=body.replace('for(i = 0; i < buffer->chunkCount && length > 0; i++)',outer+'for(i = 0; i < buffer->chunkCount && length > 0; i++)').replace('while(n > 0)',inner+'while(n > 0)').replace('for(k = 0; k < 8; k++)',bits+'for(k = 0; k < 8; k++)');body=body.replace('//Adjust byte counter',r'/*@ assert part_bound: 0<n<=65535; */'+'\n         '+r'/*@ assert part_readable: \valid_read(p+(0 .. n-1)); */'+'\n         '+r'/*@ assert part_initialized: \initialized(p+(0 .. n-1)); */'+'\n         //Adjust byte counter');
  if args.mode=='no-data':
   body=body.replace('//Is there any data to process',r'/*@ assert prefix_step: netBufferLengthSum(&buffer->chunk[0],i+1)==netBufferLengthSum(&buffer->chunk[0],i)+buffer->chunk[i].length; */'+'\n      '+r'/*@ assert prefix_bound: netBufferLengthSum(&buffer->chunk[0],i+1)<=\at(offset,Pre); */'+'\n      //Is there any data to process').replace('//Point to the first data byte',r'/*@ assert excluded_payload: \false; */'+'\n         //Point to the first data byte')
  if args.mode=='empty':body=body.replace('//Is there any data to process',r'/*@ assert excluded_data: \false; */'+'\n      //Is there any data to process')
  s=s[:start]+body+s[end:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "core/ethernet_misc.h"','#include "'+str(view/'core/ethernet_misc.h')+'"');(view/name).write_text(s)
checks={};a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/ethernet_misc.c';old=subprocess.check_output(a);a[-1]=str(view/'core/ethernet_misc.c');new=subprocess.check_output(a);assert old==new;checks['core/ethernet_misc.c']={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()};v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define ETH_FAST_CRC_SUPPORT DISABLED' in macros
entry=w/'entry.c';body=r'''union { NetBuffer buffer; struct { uint_t chunkCount,maxChunkCount;ChunkDesc chunk[4]; } fields; } storage;
 uint8_t payload[9]={'1','2','3','4','5','6','7','8','9'};
 storage.fields.chunkCount=Frama_C_unsigned_int_interval(0,4294967295U);
 uint32_t result=ethCalcCrcEx(&storage.buffer,18446744073709551615ULL,0);
 /*@ assert zero_request: result==0; */
 /*@ assert no_metadata_read: !\initialized(&storage.fields.chunk[0].length); */
 storage.fields.chunkCount=0;
 result=ethCalcCrcEx(&storage.buffer,18446744073709551615ULL,18446744073709551615ULL);
 /*@ assert zero_chunks: result==0; */
 storage.fields.chunkCount=4;
 storage.fields.chunk[0].length=2;storage.fields.chunk[0].address=&payload[0];
 storage.fields.chunk[1].length=0;storage.fields.chunk[1].address=&payload[0];
 storage.fields.chunk[2].length=3;storage.fields.chunk[2].address=&payload[2];
 storage.fields.chunk[3].length=4;storage.fields.chunk[3].address=&payload[5];
 result=ethCalcCrcEx(&storage.buffer,0,9);
 /*@ assert known_crc: result==3421780262U; */
 result=ethCalcCrcEx(&storage.buffer,0,18446744073709551615ULL);
 /*@ assert oversized_request: result==3421780262U; */
 result=ethCalcCrcEx(&storage.buffer,18446744073709551615ULL,18446744073709551615ULL);
 /*@ assert skipped_all: result==0; */
 /*@ assert unused_metadata: !\initialized(&storage.fields.chunk[0].size) && !\initialized(&storage.fields.maxChunkCount); */
 /*@ assert input_frame: payload[0]=='1' && payload[8]=='9' && storage.fields.chunkCount==4 && storage.fields.chunk[3].length==4; */
 /*@ assert deliberately_false: \false; */
''';
if args.mode=='empty' or args.entry=='empty':
 body=r'''NetBuffer buffer;
 buffer.chunkCount=Frama_C_unsigned_int_interval(0,4294967295U);
 uint32_t result=ethCalcCrcEx(&buffer,18446744073709551615ULL,0);
 /*@ assert zero_request: result==0; */
 buffer.chunkCount=0;
 size_t length=Frama_C_unsigned_long_long_interval(0,18446744073709551615ULL);
 result=ethCalcCrcEx(&buffer,18446744073709551615ULL,length);
 /*@ assert zero_chunks: result==0; */
 /*@ assert unused_metadata: !\initialized(&buffer.maxChunkCount); */
 /*@ assert deliberately_false: \false; */
'''
if args.mode=='no-data' and args.entry=='mixed':
 body=r'''union { NetBuffer buffer;struct { uint_t chunkCount,maxChunkCount;ChunkDesc chunk[4]; } fields; } storage;
 storage.fields.chunkCount=0;
 uint32_t result=ethCalcCrcEx(&storage.buffer,18446744073709551615ULL,18446744073709551615ULL);
 /*@ assert zero_chunks: result==0; */
 storage.fields.chunkCount=4;
 storage.fields.chunk[0].length=2;storage.fields.chunk[1].length=0;storage.fields.chunk[2].length=3;storage.fields.chunk[3].length=4;
 result=ethCalcCrcEx(&storage.buffer,9,18446744073709551615ULL);
 /*@ assert exact_end: result==0; */
 result=ethCalcCrcEx(&storage.buffer,18446744073709551615ULL,18446744073709551615ULL);
 /*@ assert beyond_end: result==0; */
 /*@ assert unused_metadata: !\initialized(&storage.fields.chunk[0].address) && !\initialized(&storage.fields.chunk[0].size) && !\initialized(&storage.fields.maxChunkCount); */
 /*@ assert lengths_preserved: storage.fields.chunk[0].length==2 && storage.fields.chunk[3].length==4; */
 /*@ assert deliberately_false: \false; */
'''
entry.write_text('#include "'+str(view/'core/ethernet_misc.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/ethernet_misc.c')]=str(view/'core/ethernet_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];extra={(args.baseline_tree.resolve() if args.baseline_tree else r)/name for name in ['core/ethernet_misc.c','core/ethernet_misc.h']}|{wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+(',proofEvaGeneratedEntry' if args.context=='full' else '');c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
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
