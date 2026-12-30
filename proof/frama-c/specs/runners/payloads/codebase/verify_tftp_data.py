"""Investigate TFTP DATA transitions in the explicit no-retransmission scope."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline-tree',type=pathlib.Path);p.add_argument('--implementation',choices=['modular','inlined'],required=True);p.add_argument('--context',choices=['mixed','partitioned','target-mixed','target-partitioned'],default='mixed');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'tftp').mkdir(parents=True);(view/'common').mkdir();fn='tftpClientProcessDataPacket';profile=run/'tftp__tftp_client_misc.c';target=profile/fn;need='tftpDataNeedsBlock(context,srcPort,length)';accept='tftpDataAccepted(context,srcPort,dataPacket,length)';retry='tftpDataRetransmits(context,srcPort,dataPacket,length)';full='length>=sizeof(TftpDataPacket)';active='context->state==TFTP_CLIENT_STATE_ACK'
pred=r"""/*@
 logic integer tftpDataHostBlock(uint16_t raw) = (uint16_t) SWAPINT16(raw);
 predicate tftpDataNeedsBlock{L}(TftpClientContext *c,uint16_t port,size_t length) =
  length>=sizeof(TftpDataPacket) && (c->state==TFTP_CLIENT_STATE_RRQ || (c->state==TFTP_CLIENT_STATE_ACK && port==c->serverTid));
 predicate tftpDataAccepted{L}(TftpClientContext *c,uint16_t port,TftpDataPacket *packet,size_t length) =
  tftpDataNeedsBlock(c,port,length) && tftpDataHostBlock(packet->block)==c->block;
 predicate tftpDataRetransmits{L}(TftpClientContext *c,uint16_t port,TftpDataPacket *packet,size_t length) =
  length>=sizeof(TftpDataPacket) && c->state==TFTP_CLIENT_STATE_ACK && port==c->serverTid && tftpDataHostBlock(packet->block)!=c->block;
*/
"""
lines=[' requires '+full+r' ==> \valid_read(&context->state);',' requires '+full+r' ==> \initialized(&context->state);',' requires '+full+' && '+active+r' ==> \valid_read(&context->serverTid);',' requires '+full+' && '+active+r' ==> \initialized(&context->serverTid);',' requires '+need+r' ==> \valid_read(&context->block) && \valid_read(&dataPacket->block);',' requires '+need+r' ==> \initialized(&context->block) && \initialized(&dataPacket->block);',' requires !'+retry+';',' requires '+accept+r' ==> \valid(&context->state) && \valid(&context->inDataLen) && \valid(&context->inDataPos);',' requires '+accept+r' && context->state==TFTP_CLIENT_STATE_RRQ ==> \valid(&context->serverTid);',r' terminates \true;',r' exits \false;',' behavior ignored:','  assumes !'+accept+';',r'  assigns \nothing;']
for bh,state in [('rrq','RRQ'),('ack','ACK')]:
 deps='indirect:context,indirect:context->state,indirect:context->block,indirect:dataPacket,indirect:dataPacket->block,indirect:length'+(',indirect:context->serverTid,indirect:srcPort' if bh=='ack' else '')
 lines+=[' behavior '+bh+':','  assumes '+accept+' && context->state==TFTP_CLIENT_STATE_'+state+';',r'  assigns context->state,context->inDataPos \from '+deps+';',r'  assigns context->inDataLen \from length,'+deps+';']
 if bh=='rrq':lines += [r'  assigns context->serverTid \from srcPort,'+deps+';',r'  ensures context->serverTid==srcPort;']
 else:lines += [r'  ensures context->serverTid==\old(context->serverTid);']
 lines += [r'  ensures context->state==TFTP_CLIENT_STATE_DATA && context->inDataLen==length-sizeof(TftpDataPacket) && context->inDataPos==0;',r'  ensures \initialized(&context->state) && \initialized(&context->inDataLen) && \initialized(&context->inDataPos) && \initialized(&context->serverTid);']
lines+=[' complete behaviors;',' disjoint behaviors;'];spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
for name in ['tftp/tftp_client_misc.c','tftp/tftp_client_misc.h']:
 source=(args.baseline_tree.resolve() if args.baseline_tree else r)/name;old=source.read_text();
 i=old.index('void '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];
 if name.endswith('.c'):s=s.replace('//Retransmit ACK packet',r'/*@ assert excluded_retransmission: \false; */'+'\n            //Retransmit ACK packet')
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "tftp/tftp_client_misc.h"','#include "'+str(view/'tftp/tftp_client_misc.h')+'"');(view/name).write_text(s)
for name in ['cpu_endian.c','cpu_endian.h']:
 old=(r.parent/'Common'/name).read_text();s=old
 if args.implementation=='inlined':
  i=s.index('uint16_t swapInt16(');a=s.rfind('/*@',0,i);z=s.index('*/',a)+2;assert not s[z:i].strip();s=s[:a]+s[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "cpu_endian.h"','#include "'+str(view/'common/cpu_endian.h')+'"');(view/'common'/name).write_text(s)
(view/'profile.h').write_text('#include "'+str(view/'common/cpu_endian.h')+'"\n#include "core/net.h"\n#include "tftp/tftp_client.h"\n'+pred+'#include "'+str(view/'tftp/tftp_client_misc.h')+'"\n')
checks={}
for name in ['tftp/tftp_client_misc.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=name;old=subprocess.check_output(a);a[-1]=str(view/name);new=subprocess.check_output(a);assert old==new;checks[name]={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()}
v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define TFTP_CLIENT_SUPPORT ENABLED' in macros and re.search(r'^#define TRACE_DEBUG\(\.\.\.\)\s*$',macros,re.M)
entry=w/'entry.c';body=r"""TftpClientContext context;TftpDataPacket packet;
 size_t shortLength=Frama_C_interval(0,3);
 tftpClientProcessDataPacket(NULL,0,NULL,shortLength);
 /*@ assert untouched_short: !\initialized(&context.state); */
 context.state=Frama_C_unsigned_int_interval(8,4294967295U);
 tftpClientProcessDataPacket(&context,0,NULL,18446744073709551615ULL);
 /*@ assert inactive: context.state>=8 && !\initialized(&context.block) && !\initialized(&context.inDataLen); */
 context.state=TFTP_CLIENT_STATE_RRQ;packet.block=0x1100;context.block=17;uint16_t port=Frama_C_interval(0,65535);
 tftpClientProcessDataPacket(&context,port,&packet,4);
 /*@ assert rrq: context.state==TFTP_CLIENT_STATE_DATA && context.serverTid==port && context.inDataLen==0 && context.inDataPos==0; */
 /*@ assert partial: !\initialized(&context.socket) && !\initialized(&packet.opcode); */
 context.state=TFTP_CLIENT_STATE_ACK;
 tftpClientProcessDataPacket(&context,port,&packet,18446744073709551615ULL);
 /*@ assert ack: context.state==TFTP_CLIENT_STATE_DATA && context.serverTid==port && context.inDataLen==18446744073709551611ULL && context.inDataPos==0; */
 context.state=TFTP_CLIENT_STATE_RRQ;context.block=18;
 tftpClientProcessDataPacket(&context,port,&packet,4);
 /*@ assert rrq_wrong_block: context.state==TFTP_CLIENT_STATE_RRQ && context.inDataLen==18446744073709551611ULL; */
 context.state=TFTP_CLIENT_STATE_ACK;context.serverTid=123;
 tftpClientProcessDataPacket(&context,124,NULL,18446744073709551615ULL);
 /*@ assert wrong_port: context.state==TFTP_CLIENT_STATE_ACK && context.serverTid==123 && context.inDataLen==18446744073709551611ULL; */
 /*@ assert deliberately_false: \false; */
"""
if args.context in ['partitioned','target-partitioned']:body=body.replace('uint16_t port=Frama_C_interval(0,65535);','uint16_t port=123;')
entry.write_text('#include "'+str(view/'tftp/tftp_client_misc.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('tftp/tftp_client_misc.c')]=str(view/'tftp/tftp_client_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
a[a.index('-then'):a.index('-then')]=[str(view/'common/cpu_endian.c')];ev[ev.index('-main'):ev.index('-main')]=[str(view/'common/cpu_endian.c')]
if args.implementation=='inlined':a[a.index('-then'):a.index('-then')]=['-inline-calls','swapInt16'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls','swapInt16']
extra={(args.baseline_tree.resolve() if args.baseline_tree else r)/name for name in ['tftp/tftp_client_misc.c','tftp/tftp_client_misc.h']}|{wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+('' if args.context.startswith('target-') else ',proofEvaGeneratedEntry');c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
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
