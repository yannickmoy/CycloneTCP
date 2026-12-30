"""Investigate TCP option insertion, conditional input reads and checked rejection paths."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections,shutil
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','general','reject'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='tcpAddOption';view=w/'view';view.mkdir()
read='length<=UINT8_MAX-sizeof(TcpOption)';fits='(segment->dataOffset*4+length+sizeof(TcpOption)<=TCP_MAX_HEADER_LENGTH)';active='('+read+' && '+fits+')';start='(segment->dataOffset*4-sizeof(TcpHeader))';pad='((4-((length+sizeof(TcpOption))%4))%4)';value_start='('+start+'+'+pad+'+sizeof(TcpOption))'
lines=[' requires '+read+r' ==> \valid_read(&segment->dataOffset);',' requires '+read+r' ==> \initialized(&segment->dataOffset);']
if args.scope=='reject':lines+=[' requires '+read+' ==> !'+fits+';']
else:
 lines+=[' requires '+active+' ==> sizeof(TcpHeader)/4<=segment->dataOffset;',' requires '+active+r' ==> \valid(&segment->dataOffset);',' requires '+active+r' ==> \valid(segment->options+(0 .. TCP_MAX_HEADER_LENGTH-sizeof(TcpHeader)-1));']
 for clause in [r'\valid_read((const uint8_t *)value+(0 .. length-1))',r'\initialized((const uint8_t *)value+(0 .. length-1))',r'\separated((const uint8_t *)value+(0 .. length-1),segment->options+('+value_start+' .. '+value_start+'+length-1))']:
  lines+=[' requires '+active+' && length>0 ==> '+clause+';']
lines += [r' terminates \true;',r' exits \false;']
if args.scope=='reject':lines += [r' assigns \result \from length,segment->dataOffset,indirect:length,indirect:segment,indirect:segment->dataOffset;',r' ensures \result==ERROR_FAILURE;']
else:
 lines += [' assigns \\result,segment[0 .. ('+active+'?0:-1)].dataOffset,segment->options[0 .. ('+active+'?TCP_MAX_HEADER_LENGTH-sizeof(TcpHeader)-1:-1)];',' ensures \\result==(\\old('+active+')?NO_ERROR:ERROR_FAILURE);',' ensures \\old('+active+') ==> segment->dataOffset==(\\old(segment->dataOffset)*4+length+sizeof(TcpOption)+3)/4;']
spec='/*@\n'+'\n'.join(lines)+'\n*/'
for file in ['tcp_misc.c','tcp_misc.h']:
 old=(r/'core'/file).read_text();s=old
 if args.scope!='baseline':
  i=s.index('error_t '+fn+'(');start_contract=s.rfind('/*@',0,i);end=s.index('*/',start_contract)+2
  if s[end:i].strip():
   assert file.endswith('.h');start_contract=i
  s=s[:start_contract]+spec+'\n'+s[i:]
 if args.scope=='general' and file.endswith('.c'):
  i=s.index('error_t '+fn+'(');k=s.index('         loop invariant padding:',i);s=s[:k]+r'         loop invariant progress: i+paddingSize==\at(segment->dataOffset,Pre)*4-sizeof(TcpHeader)+((4-((\at(length,Pre)+sizeof(TcpOption))%4))%4);'+'\n'+s[k:]
 if args.scope=='reject' and file.endswith('.c'):
  i=s.index('error_t '+fn+'(');k=s.index('      //Index of the first available byte',i);s=s[:k]+r'      /*@ assert scope_no_insertion: \false; */'+'\n'+s[k:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"')
 (view/file).write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]='core/tcp_misc.c';old=subprocess.check_output(native,cwd=r);native[-1]=str(view/'tcp_misc.c');new=subprocess.check_output(native,cwd=r);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c'
if args.scope=='reject':
 body=r"""error_t e;
 uint8_t oversized=(uint8_t)Frama_C_interval(254,255);e=tcpAddOption(NULL,255,NULL,oversized);/*@ assert oversized_rejected: e==ERROR_FAILURE; */
 TcpHeader full;full.dataOffset=15;e=tcpAddOption(&full,0,NULL,(uint8_t)Frama_C_interval(0,253));/*@ assert full_rejected: e==ERROR_FAILURE; */
 /*@ assert offset_unchanged: full.dataOffset==15; */
 /*@ assert unused_sequence: !\initialized(&full.seqNum); */
 TcpHeader arbitrary;arbitrary.dataOffset=Frama_C_interval(0,15);uint8_t old=arbitrary.dataOffset;
 e=tcpAddOption(&arbitrary,(uint8_t)Frama_C_interval(0,255),NULL,(uint8_t)Frama_C_interval(59,253));/*@ assert large_rejected: e==ERROR_FAILURE; */
 /*@ assert arbitrary_offset: arbitrary.dataOffset==old; */
"""
else:
 body=r"""union {TcpHeader header;uint8_t bytes[TCP_MAX_HEADER_LENGTH];} packet;uint8_t value[255]={0};error_t e;
 /*@ loop invariant 0<=i<=TCP_MAX_HEADER_LENGTH; loop invariant \forall integer k;0<=k<i ==> \initialized(&packet.bytes[k]); loop assigns i,packet.bytes[0 .. TCP_MAX_HEADER_LENGTH-1]; loop variant TCP_MAX_HEADER_LENGTH-i; */
 for(size_t i=0;i<TCP_MAX_HEADER_LENGTH;i++)packet.bytes[i]=(uint8_t)(i*17U+3U);
 packet.header.dataOffset=Frama_C_interval(5,15);uint8_t length=(uint8_t)Frama_C_interval(0,255);uint8_t kind=(uint8_t)Frama_C_interval(0,255);
 e=tcpAddOption(&packet.header,kind,value,length);
 /*@ assert status: e==NO_ERROR || e==ERROR_FAILURE; */
 /*@ assert header_range: 5<=packet.header.dataOffset<=15; */
"""
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'tcp_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'tcp_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if args.scope=='reject':
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if mode=='eva' and (w/'eva/properties.csv').exists():
   rs=[x for x in csv.DictReader((w/'eva/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/'eva/result.json',{'checks':rs});print('Eva',collections.Counter(x['status'] for x in rs),flush=True)
 if (w/'independent/report.json').exists():
  g=json.load((w/'independent/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'independent/command.log').read_text())==[str(len(g))];assert any('_assert_rte' in x['goal'] for x in g);v.write_json(w/'independent/result.json',{'goals':g,'accepted_general':False});print(args.scope,sum(x['passed'] for x in g),len(g),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
 if (w/'combined/report.json').exists():
  g=json.load((w/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'combined/command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((w/'combined/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(w/'combined/result.json',{'goals':g,'checks':rs});print('Combined',sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
