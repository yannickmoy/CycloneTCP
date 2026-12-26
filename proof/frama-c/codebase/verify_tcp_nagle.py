"""Check TCP Nagle no-transmission branches with the verified zero-mask event helper."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections,shutil
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--helper-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','no-send'],required=True);args=p.parse_args();run=args.run.resolve();helper=args.helper_run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';view.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='tcpNagleAlgo';checked=args.scope=='no-send'
window=r'\min(socket->sndWnd,\min(socket->txBufferSize,socket->cwnd))';usable='(uint32_t)('+window+'-(uint32_t)(socket->sndNxt-socket->sndUna))'
fields=[('state',None),('eventMask',None),('interface',None),('sndWnd',None),('cwnd',None),('sndUser',None),('sndNxt',None),('sndUna',None),('txBufferSize',None),('rcvUser','(socket->state==TCP_STATE_ESTABLISHED || socket->state==TCP_STATE_FIN_WAIT_1 || socket->state==TCP_STATE_FIN_WAIT_2)'),('synQueue','socket->state==TCP_STATE_LISTEN')]
lines=[r' requires \valid(&socket->eventFlags);']
for field,guard in fields:
 prefix=' requires '+(guard+' ==> ' if guard else '');lines+=[prefix+'\\valid_read(&socket->'+field+');',prefix+'\\initialized(&socket->'+field+');']
lines += [r' requires socket->interface==\null || \object_pointer(socket->interface);',r' requires socket->interface!=\null ==> \valid_read(&socket->interface->linkState);',r' requires socket->interface!=\null ==> \initialized(&socket->interface->linkState);',r' requires socket->state==TCP_STATE_LISTEN ==> (socket->synQueue==\null || \object_pointer(socket->synQueue));',r' requires socket->eventMask==0;',' requires socket->sndUser==0 || (int32_t)('+usable+')<=0;',r' terminates \true;',r' exits \false;']
reads=['socket->'+field for field,_ in fields]+[r'socket->interface[0 .. (socket->interface!=\null?0:-1)].linkState','flags'];lines+=[' assigns \\result,socket->eventFlags \\from '+','.join(reads+['indirect:'+x for x in reads]+['indirect:socket'])+';',r' ensures \result==NO_ERROR;',r' ensures socket->eventFlags==0;',r' ensures \initialized(&socket->eventFlags);'];spec='/*@\n'+'\n'.join(lines)+'\n*/'
for file in ['tcp_misc.c','tcp_misc.h']:
 old=(r/'core'/file).read_text();s=(helper/'view'/file).read_text().replace(str(helper/'view/tcp_misc.h'),'core/tcp_misc.h') if checked else old
 if checked:
  i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
  if file.endswith('.c'):
   i=s.index('error_t '+fn+'(');k=s.index('   while(socket->sndUser > 0 && !error)',i);ann='   /*@\n      loop invariant status: error==NO_ERROR;\n      loop invariant window: u=='+usable+';\n      loop assigns n,u,error;\n      loop variant 0;\n   */\n';s=s[:k]+ann+s[k:];k=s.index('      //Calculate the number of bytes to send at a time',i);s=s[:k]+r'      /*@ assert scope_no_send: \false; */'+'\n'+s[k:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"')
 (view/file).write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]='core/tcp_misc.c';old=subprocess.check_output(native,cwd=r);native[-1]=str(view/'tcp_misc.c');new=subprocess.check_output(native,cwd=r);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=r"""Socket empty;NetInterface iface;error_t e;
 empty.state=(TcpState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);empty.eventMask=0;empty.interface=&iface;iface.linkState=Frama_C_interval(INT32_MIN,INT32_MAX);empty.synQueue=NULL;
 empty.sndWnd=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);empty.cwnd=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);empty.sndUser=0;empty.sndNxt=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);empty.sndUna=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);empty.txBufferSize=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);empty.rcvUser=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint_t flags=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);e=tcpNagleAlgo(&empty,flags);
 /*@ assert empty_ok: e==NO_ERROR; */
 /*@ assert empty_mask: empty.eventFlags==0; */
 /*@ assert unused_empty_mss: !\initialized(&empty.smss); */
 Socket blocked;blocked.state=TCP_STATE_CLOSED;blocked.eventMask=0;blocked.interface=NULL;blocked.sndWnd=0;blocked.cwnd=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);blocked.txBufferSize=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);blocked.sndUser=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);blocked.sndUna=0;
 uint32_t usable=(uint32_t)Frama_C_unsigned_long_long_interval(0x80000000U,UINT32_MAX);if(Frama_C_interval(0,1))usable=0;blocked.sndNxt=0U-usable;
 e=tcpNagleAlgo(&blocked,flags);
 /*@ assert blocked_ok: e==NO_ERROR; */
 /*@ assert blocked_mask: blocked.eventFlags==0; */
 /*@ assert unused_blocked_mss: !\initialized(&blocked.smss); */
 /*@ assert unused_receive: !\initialized(&blocked.rcvUser); */
 /*@ assert unused_event: !\initialized(&blocked.event); */
 /*@ assert deliberately_false: \false; */
""";entry.write_text('#include "'+str(view/'tcp_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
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
