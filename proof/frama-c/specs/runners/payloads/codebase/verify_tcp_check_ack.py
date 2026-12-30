"""Check TCP missing-ACK and old-ACK early returns in the keepalive-enabled profile."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections,shutil
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','early'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='tcpCheckAck';view=w/'view';view.mkdir()
ack='((segment->flags&TCP_FLAG_ACK)!=0)'
lines=[r' requires \valid_read(&segment->flags);',r' requires \initialized(&segment->flags);']
for field in ['segment->ackNum','socket->sndUna']:lines+=[' requires '+ack+' ==> \\valid_read(&'+field+');',' requires '+ack+' ==> \\initialized(&'+field+');']
active='('+ack+' && socket->keepAliveEnabled!=0)'
lines+=[' requires '+ack+r' ==> \valid_read(&socket->keepAliveEnabled);',' requires '+ack+r' ==> \initialized(&socket->keepAliveEnabled);',' requires '+active+r' ==> \valid(&socket->keepAliveProbeCount);',' requires '+active+r' ==> \separated(&socket->keepAliveProbeCount,&segment->ackNum);',' requires '+ack+' ==> (int32_t)(uint32_t)(segment->ackNum-socket->sndUna)<0;',r' terminates \true;',r' exits \false;',' assigns \\result,socket[0 .. ('+active+'?0:-1)].keepAliveProbeCount \\from segment->flags,segment->ackNum,socket->sndUna,socket->keepAliveEnabled,indirect:segment,indirect:socket,indirect:segment->flags,indirect:segment->ackNum,indirect:socket->sndUna,indirect:socket->keepAliveEnabled;',' ensures \\result==(\\old('+ack+')?NO_ERROR:ERROR_FAILURE);',' ensures \\old('+active+') ==> socket->keepAliveProbeCount==0;',' ensures \\old('+active+r') ==> \initialized(&socket->keepAliveProbeCount);'];spec='/*@\n'+'\n'.join(lines)+'\n*/'
for file in ['tcp_misc.c','tcp_misc.h']:
 old=(r/'core'/file).read_text();s=old
 if args.scope!='baseline':
  i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
  if file.endswith('.c'):
   i=s.index('error_t '+fn+'(')
   for marker,label in [('      //Send an ACK segment indicating the current send sequence number','scope_no_ack_send'),('   //Zero window probes have been sent?','scope_no_ack_update')]:
    k=s.index(marker,i);s=s[:k]+'   /*@ assert '+label+r': \false; */'+'\n'+s[k:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"')
 (view/file).write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]='core/tcp_misc.c';old=subprocess.check_output(native,cwd=r);native[-1]=str(view/'tcp_misc.c');new=subprocess.check_output(native,cwd=r);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=r"""TcpHeader missing;error_t e;missing.flags=TCP_FLAG_SYN|TCP_FLAG_FIN|TCP_FLAG_RST|TCP_FLAG_PSH|TCP_FLAG_URG;
 size_t length=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);e=tcpCheckAck(NULL,&missing,length);
 /*@ assert missing_ack: e==ERROR_FAILURE; */
 /*@ assert unused_ack: !\initialized(&missing.ackNum); */
 Socket socket;TcpHeader old;old.flags=TCP_FLAG_ACK;socket.keepAliveEnabled=Frama_C_interval(INT32_MIN,INT32_MAX);socket.sndUna=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint32_t difference=(uint32_t)Frama_C_unsigned_long_long_interval(0x80000000U,UINT32_MAX);old.ackNum=socket.sndUna+difference;
 e=tcpCheckAck(&socket,&old,length);
 /*@ assert old_ack: e==NO_ERROR; */
 /*@ assert unused_next: !\initialized(&socket.sndNxt); */
 /*@ assert unused_event: !\initialized(&socket.eventMask); */
 /*@ assert keepalive_reset: socket.keepAliveEnabled!=0 ==> socket.keepAliveProbeCount==0; */
 /*@ assert keepalive_unused: socket.keepAliveEnabled==0 ==> !\initialized(&socket.keepAliveProbeCount); */
 /*@ assert deliberately_false: \false; */
""";entry.write_text('#include "'+str(view/'tcp_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\n#if TCP_KEEP_ALIVE_SUPPORT != ENABLED\n#error This proof profile requires enabled TCP keepalive\n#endif\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'tcp_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='qed' if args.scope=='baseline' else 'alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if args.scope!='baseline':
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
