"""Investigate VLAN encoding with first-chunk contiguous headroom or short offsets."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline-tree',type=pathlib.Path);p.add_argument('--mode',choices=['first-chunk','first-chunk-values','short'],default='first-chunk');p.add_argument('--context',choices=['full','target'],default='target');args=p.parse_args();args.implementation='inlined';run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);(view/'common').mkdir();fn='ethEncodeVlanTag';profile=run/'core__ethernet_misc.c';target=profile/fn;full='*offset>=sizeof(VlanTag)';region='((uint8_t*)buffer->chunk[0].address)+(*offset-sizeof(VlanTag) .. *offset-1)';post='((VlanTag*)((uint8_t*)\old(buffer->chunk[0].address)+\old(*offset)-sizeof(VlanTag)))'
pred=r"""/*@
 logic integer vlanEncodedPriority(uint16_t id,int8_t pcp) = pcp<0?id:(id%8192)+(pcp%8)*8192;
 logic integer vlanEncodedTci(uint16_t id,int8_t pcp,int8_t dei) = dei<0?vlanEncodedPriority(id,pcp):(vlanEncodedPriority(id,pcp) & 61439)+(dei%2)*4096;
*/
"""
lines=[r' requires \valid_read(offset);',r' requires \initialized(offset);']
if args.mode=='short':lines+=[' requires !('+full+');']
else:
 lines+=[' requires '+full+r' ==> \valid(offset);',' requires '+full+r' ==> \valid_read(&buffer->chunkCount);',' requires '+full+r' ==> \initialized(&buffer->chunkCount);',' requires '+full+' ==> buffer->chunkCount>0;',' requires '+full+r' ==> \valid_read(&buffer->chunk[0].length) && \valid_read(&buffer->chunk[0].address);',' requires '+full+r' ==> \initialized(&buffer->chunk[0].length) && \initialized(&buffer->chunk[0].address);',' requires '+full+' ==> *offset<=buffer->chunk[0].length;',' requires '+full+r' ==> \object_pointer((char*)buffer->chunk[0].address);',' requires '+full+r' ==> \valid('+region+');']
 for place in ['&buffer->chunkCount','&buffer->chunk[0].length','&buffer->chunk[0].address',region]:lines+=[' requires '+full+r' ==> \separated(offset,'+place+');']
lines += [r' terminates \true;',r' exits \false;',' behavior short_offset:','  assumes !('+full+');',r'  assigns \result \from indirect:offset,indirect:*offset;',r'  ensures \result==ERROR_INVALID_PARAMETER;']
if args.mode!='short':
 lines += [' behavior encoded:','  assumes '+full+';',r'  assigns \result \from indirect:offset,indirect:*offset;',r'  assigns *offset \from *offset,indirect:offset,indirect:*offset;',r'  assigns ((uint8_t*)buffer->chunk[0].address)[*offset-sizeof(VlanTag) .. *offset-1] \from vlanId,vlanPcp,vlanDei,type,indirect:buffer,indirect:offset,indirect:*offset,indirect:buffer->chunkCount,indirect:buffer->chunk[0].length,indirect:buffer->chunk[0].address,indirect:vlanPcp,indirect:vlanDei;',r'  ensures \result==NO_ERROR;',r'  ensures *offset==\old(*offset)-sizeof(VlanTag);',r'  ensures \initialized(offset);']
 if args.mode=='first-chunk-values':lines += ['  ensures '+post+r'->tci==(uint16_t)NTOHS(vlanEncodedTci(vlanId,vlanPcp,vlanDei));','  ensures '+post+r'->type==(uint16_t)NTOHS(type);']
lines += [' complete behaviors;',' disjoint behaviors;'];spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
files=['core/ethernet_misc.c','core/ethernet_misc.h','core/net_mem.c','core/net_mem.h'];headers=[x for x in files if x.endswith('.h')]
for name in files:
 old=((args.baseline_tree.resolve() if args.baseline_tree else r)/name).read_text();s=old
 if name in ['core/ethernet_misc.c','core/ethernet_misc.h']:
  i=s.index('error_t '+fn+'(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+spec+s[i:]
  if name.endswith('.c'):
   f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']]
   body=body.replace('vlanId = (((uint16_t) vlanPcp',r'/*@ assert pcp_cast_bound: 0<=(uint16_t)vlanPcp<=127; */'+'\n      '+r'/*@ assert pcp_shift_identity: ((uint16_t)vlanPcp << VLAN_PCP_POS)==8192*(integer)(uint16_t)vlanPcp; */'+'\n      vlanId = (((uint16_t) vlanPcp').replace('vlanId = (((uint16_t) vlanDei',r'/*@ assert dei_cast_bound: 0<=(uint16_t)vlanDei<=127; */'+'\n      '+r'/*@ assert dei_shift_identity: ((uint16_t)vlanDei << VLAN_DEI_POS)==4096*(integer)(uint16_t)vlanDei; */'+'\n      vlanId = (((uint16_t) vlanDei');s=s[:f['body_start']]+body+s[f['end']:]
  if name.endswith('.c') and args.mode=='short':
   f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']].replace('//Valid PCP value?',r'/*@ assert excluded_encode: \false; */'+'\n   //Valid PCP value?');s=s[:f['body_start']]+body+s[f['end']:]
 if name in ['core/net_mem.c','core/net_mem.h']:
  i=s.index('void *netBufferAt(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
  if name.endswith('.c'):
   f=next(x for x in inventory.definitions(s) if x['name']=='netBufferAt');body=s[f['body_start']:f['end']];body=re.sub(r'/\*@.*?\*/','',body,flags=re.S)
   inv=r'/*@ loop invariant first: i==0 && buffer->chunkCount>0;'+ '\n'+r' loop invariant fits: offset<buffer->chunk[0].length && length==0;'+'\n'+r' loop invariant initial: data==\null && \initialized(&i) && \initialized(&offset) && \initialized(&data);'+'\n'+r' loop assigns i,offset,data;'+'\n'+r' loop variant buffer->chunkCount-i; */'+'\n   '
   body=body.replace('for(i = 0;',inv+'for(i = 0;');s=s[:f['body_start']]+body+s[f['end']:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for h in headers:s=s.replace('#include "'+h+'"','#include "'+str(view/h)+'"')
 (view/name).write_text(s)
for name in ['cpu_endian.c','cpu_endian.h']:
 old=(r.parent/'Common'/name).read_text();s=old;i=s.index('uint16_t swapInt16(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "cpu_endian.h"','#include "'+str(view/'common/cpu_endian.h')+'"');(view/'common'/name).write_text(s)
(view/'profile.h').write_text('#include "'+str(view/'common/cpu_endian.h')+'"\n#include "'+str(view/'core/net_mem.h')+'"\n#include "core/net.h"\n'+pred+'#include "'+str(view/'core/ethernet_misc.h')+'"\n')
checks={}
for name in ['core/ethernet_misc.c','core/net_mem.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=name;old=subprocess.check_output(a);a[-1]=str(view/name);new=subprocess.check_output(a);assert old==new;checks[name]={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()}
v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define ETH_SUPPORT ENABLED' in macros and '#define _CPU_BIG_ENDIAN' not in macros
entry=w/'entry.c';body='size_t offset;error_t error;\n'
for k in range(4):body+='offset='+str(k)+';error=ethEncodeVlanTag(NULL,&offset,65535,-128,127,65535);\n'+r'/*@ assert short_'+str(k)+': error==ERROR_INVALID_PARAMETER && offset=='+str(k)+'; */\n'
if args.mode!='short':body+=r"""union { NetBuffer buffer;struct { uint_t chunkCount,maxChunkCount;ChunkDesc chunk[1]; } fields; } storage;
 uint8_t bytes[8];storage.fields.chunkCount=4294967295U;storage.fields.chunk[0].length=8;storage.fields.chunk[0].address=bytes;offset=4;
 error=ethEncodeVlanTag(&storage.buffer,&offset,0x1234,-1,-1,0x86dd);
 /*@ assert first_tag: error==NO_ERROR && offset==0 && bytes[0]==0x12 && bytes[1]==0x34 && bytes[2]==0x86 && bytes[3]==0xdd; */
 /*@ assert untouched_payload: !\initialized(&bytes[4]); */
 offset=8;
 error=ethEncodeVlanTag(&storage.buffer,&offset,0x1234,7,0,0x0800);
 /*@ assert overwrite_priority: error==NO_ERROR && offset==4 && bytes[4]==0xe2 && bytes[5]==0x34 && bytes[6]==8 && bytes[7]==0; */
 /*@ assert unused_metadata: !\initialized(&storage.fields.maxChunkCount) && !\initialized(&storage.fields.chunk[0].size); */
"""
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'core/ethernet_misc.c')+'"\n#include <__fc_builtin.h>\n_Static_assert(sizeof(VlanTag)==4,"Four-byte tag");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
(view/'shift.c').write_text(r'''/*@ \wp::strategy VlanShiftSMT: \prover("alt-ergo","z3","cvc5",1);
 \wp::strategy VlanShift: \tactic("Wp.range",\ingoal((x << n)),\select(x),\param("inf",0),\param("sup",127),\children(VlanShiftSMT)),VlanShiftSMT;
 \wp::proof VlanShift: pcp_shift_identity,dei_shift_identity;
*/
''')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/ethernet_misc.c')]=str(view/'core/ethernet_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='tip,alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
a[a.index('-then'):a.index('-then')]=[str(view/'common/cpu_endian.c'),str(view/'core/net_mem.c'),str(view/'shift.c')];ev[ev.index('-main'):ev.index('-main')]=[str(view/'common/cpu_endian.c'),str(view/'core/net_mem.c'),str(view/'shift.c')]
if args.implementation=='inlined':a[a.index('-then'):a.index('-then')]=['-inline-calls','swapInt16,netBufferAt'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls','swapInt16,netBufferAt']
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
