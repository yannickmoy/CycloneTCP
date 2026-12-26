"""Check TCP state transitions with the independently checked zero-mask event helper."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections,shutil
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--helper-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','zero-mask'],required=True);args=p.parse_args();run=args.run.resolve();helper=args.helper_run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';view.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='tcpChangeState';checked=args.scope=='zero-mask'
closed='newState==TCP_STATE_CLOSED';orderly='(socket->state==TCP_STATE_LAST_ACK || socket->state==TCP_STATE_TIME_WAIT)';closedwrite='('+closed+' && '+orderly+')';resetwrite='('+closed+' && !'+orderly+')'
lines=[r' requires \valid(&socket->state);',r' requires newState==TCP_STATE_CLOSED ==> \initialized(&socket->state);',r' requires \valid(&socket->eventFlags);',r' requires '+closedwrite+r' ==> \valid(&socket->closedFlag);',r' requires '+resetwrite+r' ==> \valid(&socket->resetFlag);']
fields=[('eventMask',None),('interface',None),('sndUser','(newState==TCP_STATE_ESTABLISHED || newState==TCP_STATE_CLOSE_WAIT)'),('sndNxt','(newState==TCP_STATE_ESTABLISHED || newState==TCP_STATE_CLOSE_WAIT)'),('sndUna','(newState==TCP_STATE_ESTABLISHED || newState==TCP_STATE_CLOSE_WAIT)'),('txBufferSize','(newState==TCP_STATE_ESTABLISHED || newState==TCP_STATE_CLOSE_WAIT)'),('rcvUser','(newState==TCP_STATE_ESTABLISHED || newState==TCP_STATE_FIN_WAIT_1 || newState==TCP_STATE_FIN_WAIT_2)'),('synQueue','newState==TCP_STATE_LISTEN')]
for field,guard in fields:
 prefix=' requires '+(guard+' ==> ' if guard else '');lines+=[prefix+'\\valid_read(&socket->'+field+');',prefix+'\\initialized(&socket->'+field+');']
lines += [r' requires socket->interface==\null || \object_pointer(socket->interface);',r' requires socket->interface!=\null ==> \valid_read(&socket->interface->linkState);',r' requires socket->interface!=\null ==> \initialized(&socket->interface->linkState);',r' requires newState==TCP_STATE_LISTEN ==> (socket->synQueue==\null || \object_pointer(socket->synQueue));',r' requires socket->eventMask==0;',r' terminates \true;',r' exits \false;']
reads=['socket->'+field for field,_ in fields]+['socket->state','newState',r'socket->interface[0 .. (socket->interface!=\null?0:-1)].linkState']
lines+=[' assigns socket->state,socket->eventFlags,socket[0 .. ('+closedwrite+'?0:-1)].closedFlag,socket[0 .. ('+resetwrite+'?0:-1)].resetFlag \\from '+','.join(reads+['indirect:'+x for x in reads]+['indirect:socket'])+';',r' ensures socket->state==newState;',r' ensures \initialized(&socket->state);',r' ensures socket->eventFlags==0;',r' ensures \initialized(&socket->eventFlags);',r' ensures newState==TCP_STATE_CLOSED && (\old(socket->state)==TCP_STATE_LAST_ACK || \old(socket->state)==TCP_STATE_TIME_WAIT) ==> socket->closedFlag==TRUE;',r' ensures newState==TCP_STATE_CLOSED && (\old(socket->state)==TCP_STATE_LAST_ACK || \old(socket->state)==TCP_STATE_TIME_WAIT) ==> \initialized(&socket->closedFlag);',r' ensures newState==TCP_STATE_CLOSED && !(\old(socket->state)==TCP_STATE_LAST_ACK || \old(socket->state)==TCP_STATE_TIME_WAIT) ==> socket->resetFlag==TRUE;',r' ensures newState==TCP_STATE_CLOSED && !(\old(socket->state)==TCP_STATE_LAST_ACK || \old(socket->state)==TCP_STATE_TIME_WAIT) ==> \initialized(&socket->resetFlag);']
spec='/*@\n'+'\n'.join(lines)+'\n*/'
for file in ['tcp_misc.c','tcp_misc.h']:
 old=(r/'core'/file).read_text();s=(helper/'view'/file).read_text().replace(str(helper/'view/tcp_misc.h'),'core/tcp_misc.h') if checked else old
 if checked:
  i=s.index('void '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"')
 (view/file).write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]='core/tcp_misc.c';old=subprocess.check_output(native,cwd=r);native[-1]=str(view/'tcp_misc.c');new=subprocess.check_output(native,cwd=r);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=r'''Socket socket;NetInterface iface;
 socket.state=(TcpState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 TcpState old=socket.state;TcpState next=(TcpState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 socket.closedFlag=Frama_C_interval(INT32_MIN,INT32_MAX);socket.resetFlag=Frama_C_interval(INT32_MIN,INT32_MAX);
 bool_t oldClosed=socket.closedFlag,oldReset=socket.resetFlag;
 socket.sndUser=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);socket.sndNxt=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);socket.sndUna=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);socket.txBufferSize=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);socket.rcvUser=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 socket.synQueue=NULL;socket.interface=&iface;iface.linkState=Frama_C_interval(INT32_MIN,INT32_MAX);socket.eventMask=0;
 tcpChangeState(&socket,next);
 /*@ assert changed_state: socket.state==next; */
 /*@ assert no_event: socket.eventFlags==0; */
 /*@ assert closed_flag: socket.closedFlag==((next==TCP_STATE_CLOSED && (old==TCP_STATE_LAST_ACK || old==TCP_STATE_TIME_WAIT))?TRUE:oldClosed); */
 /*@ assert reset_flag: socket.resetFlag==((next==TCP_STATE_CLOSED && !(old==TCP_STATE_LAST_ACK || old==TCP_STATE_TIME_WAIT))?TRUE:oldReset); */
 Socket fresh;fresh.interface=NULL;fresh.eventMask=0;
 tcpChangeState(&fresh,TCP_STATE_SYN_SENT);
 /*@ assert fresh_state: fresh.state==TCP_STATE_SYN_SENT; */
 /*@ assert unused_closed: !\initialized(&fresh.closedFlag); */
 /*@ assert unused_reset: !\initialized(&fresh.resetFlag); */
 /*@ assert unused_event: !\initialized(&fresh.event); */
 Socket proper;proper.state=TCP_STATE_LAST_ACK;proper.interface=NULL;proper.eventMask=0;
 tcpChangeState(&proper,TCP_STATE_CLOSED);
 /*@ assert proper_closed: proper.closedFlag==TRUE; */
 /*@ assert proper_reset_unused: !\initialized(&proper.resetFlag); */
 Socket listener;TcpSynQueueItem opaque;listener.interface=NULL;listener.eventMask=0;listener.synQueue=&opaque;
 tcpChangeState(&listener,TCP_STATE_LISTEN);
 /*@ assert opaque_queue: !\initialized(&opaque.next); */
 /*@ assert deliberately_false: \false; */
''';entry.write_text('#include "'+str(view/'tcp_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'tcp_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5' if checked else 'qed';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print','-wp-no-split-switch','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn+',tcpUpdateEvents,osSetEvent'
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'))|set((helper/'view').glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if checked:
  fam=list(a)
  for flag in ['-wp-fct','-rte-initialized']:fam[fam.index(flag)+1]=fn+',tcpUpdateEvents'
  fam[fam.index('-wp-report-json')+1]=str(w/'family/report.json');fam[fam.index('-wp-session')+1]=str(w/'family/session');jobs.append(('family',fam))
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',tcpUpdateEvents,proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'tcpUpdateEvents','osSetEvent','proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
