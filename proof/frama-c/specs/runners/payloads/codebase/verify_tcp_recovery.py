"""Investigate TCP congestion recovery with a checked pre-allocation retransmission helper."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections,shutil
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','empty-queue'],required=True);p.add_argument('--helper-run',type=pathlib.Path,required=True);p.add_argument('--function',choices=['tcpFastRetransmit','tcpFastRecovery','tcpFastLossRecovery'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn=args.function;helper=args.helper_run.resolve();view=w/'view';view.mkdir()
full='((int32_t)(uint32_t)(segment->ackNum-socket->recover)>0)'
lines=[]
def req(field,guard=None,write=False,init=True):
 prefix=' requires '+(guard+' ==> ' if guard else '')
 lines.append(prefix+('\\valid' if write else '\\valid_read')+'(&'+field+');')
 if init:lines.append(prefix+'\\initialized(&'+field+');')
if fn=='tcpFastRetransmit':
 for x in ['sndNxt','sndUna','smss','retransmitQueue']:req('socket->'+x)
 lines.append(r' requires socket->retransmitQueue==\null;')
 for x in ['ssthresh','recover','cwnd','congestState']:req('socket->'+x,write=True,init=False)
 lines += [r' terminates \true;',r' exits \false;']
 fields=['socket->'+x for x in ['sndNxt','sndUna','smss','retransmitQueue']]
 lines.append(' assigns socket->ssthresh,socket->recover,socket->cwnd,socket->congestState \\from '+','.join(fields+['indirect:'+x for x in fields]+['indirect:socket'])+';')
 thresh='\\max((uint32_t)(socket->sndNxt-socket->sndUna)/2,(uint32_t)socket->smss*2)'
 lines += [' ensures socket->ssthresh==\\old('+thresh+');',r' ensures socket->recover==(uint32_t)(\old(socket->sndNxt)-1);',' ensures socket->cwnd==(uint32_t)(\\old('+thresh+')+\\old(socket->smss)*TCP_FAST_RETRANSMIT_THRES);',' ensures socket->congestState==TCP_CONGEST_STATE_RECOVERY;']
 for x in ['ssthresh','recover','cwnd','congestState']:lines.append(' ensures \\initialized(&socket->'+x+');')
else:
 for x in ['segment->ackNum','socket->recover']:req(x)
 req('socket->retransmitQueue','!'+full)
 lines.append(' requires !'+full+r' ==> socket->retransmitQueue==\null;')
 req('socket->congestState',write=True,init=False)
 if fn=='tcpFastRecovery':
  req('socket->ssthresh',full);req('socket->smss','!'+full);req('socket->cwnd','!'+full)
  writeguard='('+full+' || socket->cwnd>n || n>=socket->smss)'
  req('socket->cwnd',writeguard,write=True,init=False)
 lines += [r' terminates \true;',r' exits \false;']
 fields=['segment->ackNum','socket->recover','socket->retransmitQueue']
 if fn=='tcpFastRecovery':fields+=['socket->ssthresh','socket->cwnd','socket->smss','n']
 locations='socket->congestState'
 if fn=='tcpFastRecovery':locations+=',(&socket->cwnd)[0 .. (\\at('+writeguard+',Pre)?0:-1)]'
 lines.append(' assigns '+locations+' \\from '+','.join(fields+['indirect:'+x for x in fields]+['indirect:socket','indirect:segment'])+';')
 state='TCP_CONGEST_STATE_RECOVERY' if fn=='tcpFastRecovery' else 'TCP_CONGEST_STATE_LOSS_RECOVERY'
 lines+=[' ensures socket->congestState==(\\old('+full+')?TCP_CONGEST_STATE_IDLE:'+state+');',r' ensures \initialized(&socket->congestState);']
 if fn=='tcpFastRecovery':lines+=[' ensures socket->cwnd==(\\old('+full+')?\\old(socket->ssthresh):(uint32_t)((\\old(socket->cwnd)>n?\\old(socket->cwnd)-n:\\old(socket->cwnd))+(n>=\\old(socket->smss)?\\old(socket->smss):0)));',r' ensures \initialized(&socket->cwnd);']
spec='/*@\n'+'\n'.join(lines)+'\n*/'
if args.scope!='baseline':
 hg=json.load((helper/'independent/report.json').open());assert len(hg)==251 and all(x['passed'] for x in hg)
 recorded=json.load((helper/'inputs-before.json').open())
 for path,h in recorded.items():
  if pathlib.Path(path).suffix in ['.c','.h']:assert v.digest(pathlib.Path(path))==h,path
for file in ['tcp_misc.c','tcp_misc.h']:
 original=(r/'core'/file).read_text()
 s=original if args.scope=='baseline' else (helper/'view'/file).read_text().replace(str(helper/'view/tcp_misc.h'),'core/tcp_misc.h')
 if args.scope!='baseline':
  i=s.index('void '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
 assert v.verify.tokens(original)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"')
 (view/file).write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]='core/tcp_misc.c';old=subprocess.check_output(native,cwd=r);native[-1]=str(view/'tcp_misc.c');new=subprocess.check_output(native,cwd=r);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body='Socket socket;socket.retransmitQueue=NULL;\n'
if fn=='tcpFastRetransmit':
 for f in ['sndNxt','sndUna']:body+='socket.'+f+'=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);\n'
 body+='socket.smss=(uint16_t)Frama_C_interval(0,UINT16_MAX);tcpFastRetransmit(&socket);\n'
 body+=r'/*@ assert recovery: socket.congestState==TCP_CONGEST_STATE_RECOVERY; */'+'\n'
 body+=r'/*@ assert initialized: \initialized(&socket.ssthresh) && \initialized(&socket.recover) && \initialized(&socket.cwnd); */'+'\n'
else:
 body+='TcpHeader segment;segment.ackNum=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);socket.recover=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);\n'
 if fn=='tcpFastRecovery':
  body+='socket.smss=(uint16_t)Frama_C_interval(0,UINT16_MAX);socket.cwnd=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);socket.ssthresh=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);uint32_t n=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);tcpFastRecovery(&socket,&segment,n);\n'
 else:body+='tcpFastLossRecovery(&socket,&segment);\n'
 state='TCP_CONGEST_STATE_RECOVERY' if fn=='tcpFastRecovery' else 'TCP_CONGEST_STATE_LOSS_RECOVERY'
 body+='/*@ assert state: socket.congestState==TCP_CONGEST_STATE_IDLE || socket.congestState=='+state+'; */\n'
 body+='Socket full_socket;TcpHeader full_segment;full_socket.recover=0;full_segment.ackNum=1;\n'
 if fn=='tcpFastRecovery':body+='full_socket.ssthresh=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);tcpFastRecovery(&full_socket,&full_segment,UINT32_MAX);\n'
 else:body+='tcpFastLossRecovery(&full_socket,&full_segment);\n'
 body+=r'/*@ assert full_ack: full_socket.congestState==TCP_CONGEST_STATE_IDLE; */'+'\n'
 body+=r'/*@ assert unused_queue: !\initialized(&full_socket.retransmitQueue); */'+'\n'
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'tcp_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'tcp_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='qed' if args.scope=='baseline' else 'alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn+',tcpRetransmitSegment'
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt',helper/'inputs-before.json',helper/'independent/report.json'}|set(view.glob('*.[ch]'))|set((helper/'view').glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if args.scope=='empty-queue':
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if mode=='eva' and (w/'eva/properties.csv').exists():
   rs=[x for x in csv.DictReader((w/'eva/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'tcpRetransmitSegment','proofEvaGeneratedEntry']];v.write_json(w/'eva/result.json',{'checks':rs});print('Eva',collections.Counter(x['status'] for x in rs),flush=True)
 if (w/'independent/report.json').exists():
  g=json.load((w/'independent/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'independent/command.log').read_text())==[str(len(g))];assert any('_assert_rte' in x['goal'] for x in g);v.write_json(w/'independent/result.json',{'goals':g,'accepted_general':False});print(args.scope,sum(x['passed'] for x in g),len(g),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
 if args.scope=='empty-queue' and (w/'combined/report.json').exists():
  g=json.load((w/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'combined/command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((w/'combined/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'tcpRetransmitSegment','proofEvaGeneratedEntry']];v.write_json(w/'combined/result.json',{'goals':g,'checks':rs});print('Combined',sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
