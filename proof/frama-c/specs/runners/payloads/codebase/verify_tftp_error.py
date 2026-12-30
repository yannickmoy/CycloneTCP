"""Verify TFTP ERROR guards, terminal payload read and error transition."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline-tree',type=pathlib.Path);p.add_argument('--context',choices=['tail','guards'],default='tail');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'tftp').mkdir(parents=True);(view/'common').mkdir();fn='tftpClientProcessErrorPacket';profile=run/'tftp__tftp_client_misc.c';target=profile/fn;full='length>=sizeof(TftpErrorPacket)';active='(context->state==TFTP_CLIENT_STATE_DATA || context->state==TFTP_CLIENT_STATE_ACK || context->state==TFTP_CLIENT_STATE_LAST_DATA)';accept='tftpErrorAccepted(context,srcPort,length)'
pred=r'''/*@
 predicate tftpErrorAccepted{L}(TftpClientContext *c,uint16_t port,size_t length) =
  length>=sizeof(TftpErrorPacket) && (!(c->state==TFTP_CLIENT_STATE_DATA || c->state==TFTP_CLIENT_STATE_ACK || c->state==TFTP_CLIENT_STATE_LAST_DATA) || port==c->serverTid);
*/
'''
lines=[' requires '+full+r' ==> \valid_read(&context->state);',' requires '+full+r' ==> \initialized(&context->state);',' requires '+full+' && '+active+r' ==> \valid_read(&context->serverTid);',' requires '+full+' && '+active+r' ==> \initialized(&context->serverTid);',' requires '+accept+r' ==> \valid(&context->state);',' requires '+accept+r' && length>sizeof(TftpErrorPacket)+1 ==> \object_pointer(&errorPacket->opcode);',' requires '+accept+r' && length>sizeof(TftpErrorPacket)+1 ==> \valid_read(&errorPacket->errorMsg[length-sizeof(TftpErrorPacket)-1]);',' requires '+accept+r' && length>sizeof(TftpErrorPacket)+1 ==> \initialized(&errorPacket->errorMsg[length-sizeof(TftpErrorPacket)-1]);',r' terminates \true;',r' exits \false;',' behavior ignored:','  assumes !'+accept+';',r'  assigns \nothing;',' behavior accepted:','  assumes '+accept+';',r'  assigns context->state \from indirect:context,indirect:length,indirect:context->state,indirect:context->serverTid,indirect:srcPort;',r'  ensures context->state==TFTP_CLIENT_STATE_ERROR;',r'  ensures \initialized(&context->state);',' complete behaviors;',' disjoint behaviors;'];spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
for name in ['tftp/tftp_client_misc.c','tftp/tftp_client_misc.h']:
 source=(args.baseline_tree.resolve() if args.baseline_tree else r)/name;old=source.read_text();
 if not args.baseline_tree and 'predicate tftpErrorAccepted' in old:raise RuntimeError('Adopted source: pass --baseline-tree for the preserved historical replay')
 i=old.index('void '+fn+'(');a=old.rfind('/*@',0,i);z=old.index('*/',a)+2;assert not old[z:i].strip();s=old[:a]+spec+old[i:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace('#include "tftp/tftp_client_misc.h"','#include "'+str(view/'tftp/tftp_client_misc.h')+'"');(view/name).write_text(s)
(view/'profile.h').write_text('#include "core/net.h"\n#include "tftp/tftp_client.h"\n'+pred+'#include "'+str(view/'tftp/tftp_client_misc.h')+'"\n')
checks={}
for name in ['tftp/tftp_client_misc.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=name;old=subprocess.check_output(a);a[-1]=str(view/name);new=subprocess.check_output(a);assert old==new;checks[name]={'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()}
v.write_json(w/'native.json',checks);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define TFTP_CLIENT_SUPPORT ENABLED' in macros and re.search(r'^#define TRACE_DEBUG\(\.\.\.\)\s*$',macros,re.M)
entry=w/'entry.c';body=r'''TftpClientContext context;
 size_t shortLength=Frama_C_interval(0,3);
 tftpClientProcessErrorPacket((TftpClientContext*)0,0,(const TftpErrorPacket*)0,shortLength);
 /*@ assert untouched_short: !\initialized(&context.state); */
 context.state=Frama_C_unsigned_int_interval(8,4294967295U);
 tftpClientProcessErrorPacket(&context,0,(const TftpErrorPacket*)0,4);
 /*@ assert inactive_accepted: context.state==TFTP_CLIENT_STATE_ERROR && !\initialized(&context.serverTid); */
 context.state=TFTP_CLIENT_STATE_DATA;context.serverTid=123;
 tftpClientProcessErrorPacket(&context,124,(const TftpErrorPacket*)0,18446744073709551615ULL);
 /*@ assert wrong_port: context.state==TFTP_CLIENT_STATE_DATA && context.serverTid==123; */
 context.state=TFTP_CLIENT_STATE_ACK;
 tftpClientProcessErrorPacket(&context,123,(const TftpErrorPacket*)0,5);
 /*@ assert ack_accepted: context.state==TFTP_CLIENT_STATE_ERROR && context.serverTid==123; */
 /*@ assert partial_context: !\initialized(&context.socket) && !\initialized(&context.outDataLen); */
 union { TftpErrorPacket packet; char bytes[8]; } storage;
 storage.bytes[7]=Frama_C_interval(0,127);
 context.state=TFTP_CLIENT_STATE_LAST_DATA;
 tftpClientProcessErrorPacket(&context,123,&storage.packet,8);
 /*@ assert tail_accepted: context.state==TFTP_CLIENT_STATE_ERROR && context.serverTid==123; */
 /*@ assert partial_packet: !\initialized(&storage.bytes[0]) && !\initialized(&storage.bytes[6]); */
 /*@ assert deliberately_false: \false; */
'''
if args.context=='guards':
 i=body.index(' union { TftpErrorPacket');j=body.index(r' /*@ assert deliberately_false:',i);body=body[:i]+body[j:]
entry.write_text('#include "'+str(view/'tftp/tftp_client_misc.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('tftp/tftp_client_misc.c')]=str(view/'tftp/tftp_client_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c') and x!='-wp-split'];a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a[a.index('-wp-no-pruning')]='-wp-pruning';a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-model','Typed']
eva_src=target/('eva/'+fn+'/command.txt');ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={(args.baseline_tree.resolve() if args.baseline_tree else r)/name for name in ['tftp/tftp_client_misc.c','tftp/tftp_client_misc.h']}|{wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 c=['-no-eva','-lib-entry','-wp-why3-config',str(run/'why3.conf')]+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
 jobs=[('eva',ev),('independent',a)]
 jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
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
