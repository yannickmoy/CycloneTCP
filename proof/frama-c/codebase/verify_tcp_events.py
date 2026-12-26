"""TCP event baseline and zero-mask scope, retaining the actual no-RTOS helper."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections,shutil
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','zero-mask'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='tcpUpdateEvents';view=w/'view';view.mkdir()
tx='(socket->state==TCP_STATE_ESTABLISHED || socket->state==TCP_STATE_CLOSE_WAIT)'
rx='(socket->state==TCP_STATE_ESTABLISHED || socket->state==TCP_STATE_FIN_WAIT_1 || socket->state==TCP_STATE_FIN_WAIT_2)'
listen='socket->state==TCP_STATE_LISTEN'
lines=[r' requires \valid(&socket->eventFlags);']
fields=[('state',None),('eventMask',None),('interface',None),('sndUser',tx),('sndNxt',tx),('sndUna',tx),('txBufferSize',tx),('rcvUser',rx),('synQueue',listen)]
for field,guard in fields:
 prefix=' requires '+(guard+' ==> ' if guard else '')
 lines += [prefix+'\\valid_read(&socket->'+field+');',prefix+'\\initialized(&socket->'+field+');']
lines += [r' requires socket->interface==\null || \object_pointer(socket->interface);',r' requires socket->interface!=\null ==> \valid_read(&socket->interface->linkState);',r' requires socket->interface!=\null ==> \initialized(&socket->interface->linkState);',r' requires socket->state==TCP_STATE_LISTEN ==> (socket->synQueue==\null || \object_pointer(socket->synQueue));',r' requires socket->eventMask==0;',r' terminates \true;',r' exits \false;']
reads=['socket->'+field for field,_ in fields]+[r'socket->interface[0 .. (socket->interface!=\null?0:-1)].linkState']
lines += [' assigns socket->eventFlags \\from '+','.join(reads+['indirect:'+x for x in reads]+['indirect:socket'])+';',r' ensures socket->eventFlags==0;',r' ensures \initialized(&socket->eventFlags);']
spec='/*@\n'+'\n'.join(lines)+'\n*/'
for file in ['tcp_misc.c','tcp_misc.h']:
 old=(r/'core'/file).read_text();s=old
 if args.scope!='baseline':
  i=s.index('void '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
  if file.endswith('.c'):
   i=s.index('void '+fn+'(');mark='      //Unblock I/O operations currently in waiting state';k=s.index(mark,i);s=s[:k]+r'      /*@ assert scope_no_signal: \false; */'+'\n'+s[k:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"')
 (view/file).write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]='core/tcp_misc.c';old=subprocess.check_output(native,cwd=r);native[-1]=str(view/'tcp_misc.c');new=subprocess.check_output(native,cwd=r);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=r"""Socket socket;NetInterface iface;OsEvent user;
 socket.state=(TcpState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 socket.sndUser=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 socket.sndNxt=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 socket.sndUna=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 socket.txBufferSize=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);
 socket.rcvUser=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 socket.synQueue=NULL;socket.interface=&iface;iface.linkState=Frama_C_interval(INT32_MIN,INT32_MAX);
 socket.eventMask=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 int choice=Frama_C_interval(0,3);
 socket.userEvent=choice==0?NULL:choice==1?&user:choice==2?&socket.eventFlags:&socket.event;
 tcpUpdateEvents(&socket);
 /*@ assert flags_initialized: \initialized(&socket.eventFlags); */
 /*@ assert flag_range: socket.eventFlags<=2047; */
 Socket masked;masked.state=TCP_STATE_CLOSED;masked.interface=NULL;masked.eventMask=0x80000000U;
 tcpUpdateEvents(&masked);
 /*@ assert no_selected_event: masked.eventFlags==0; */
 /*@ assert unused_event: !\initialized(&masked.event); */
 /*@ assert unused_user_pointer: !\initialized(&masked.userEvent); */
 Socket listener;TcpSynQueueItem opaque;listener.state=TCP_STATE_LISTEN;listener.interface=NULL;listener.eventMask=0;listener.synQueue=&opaque;
 tcpUpdateEvents(&listener);
 /*@ assert masked_listener: listener.eventFlags==0; */
 /*@ assert opaque_queue: !\initialized(&opaque.next); */
"""
if args.scope!='baseline':body=body.replace('socket.eventMask=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);','socket.eventMask=0;').replace('masked.eventMask=0x80000000U;','masked.eventMask=0;')
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'tcp_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'tcp_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='qed' if args.scope=='baseline' else 'alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn+',osSetEvent'
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 helper=list(a)
 for flag in ['-wp-fct','-rte-initialized']:helper[helper.index(flag)+1]='osSetEvent'
 helper[helper.index('-wp-prover')+1]='alt-ergo,z3,cvc5';helper[helper.index('-wp-report-json')+1]=str(w/'helper/report.json');helper[helper.index('-wp-session')+1]=str(w/'helper/session')
 jobs=[('eva',ev),('independent',a),('helper',helper)]
 if args.scope!='baseline':
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if mode=='eva' and (w/'eva/properties.csv').exists():
   rs=[x for x in csv.DictReader((w/'eva/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'osSetEvent','proofEvaGeneratedEntry']];v.write_json(w/'eva/result.json',{'checks':rs});print('Eva',collections.Counter(x['status'] for x in rs),flush=True)
 if (w/'independent/report.json').exists():
  g=json.load((w/'independent/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'independent/command.log').read_text())==[str(len(g))];assert any('_assert_rte' in x['goal'] for x in g);v.write_json(w/'independent/result.json',{'goals':g,'accepted_general':False});print(args.scope,sum(x['passed'] for x in g),len(g),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
 if (w/'combined/report.json').exists():
  g=json.load((w/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'combined/command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((w/'combined/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'osSetEvent','proofEvaGeneratedEntry']];v.write_json(w/'combined/result.json',{'goals':g,'checks':rs});print('Combined',sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
 if (w/'helper/report.json').exists():
  g=v.check_goals(w/'helper','osSetEvent');print('actual osSetEvent',g,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
