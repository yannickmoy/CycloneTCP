'''Check TCP listening with guarded error inputs and the actual zero-mask state/event helpers.'''
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections,shutil
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--helper-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','zero-mask'],required=True);args=p.parse_args();run=args.run.resolve();helper=args.helper_run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='tcpListen';checked=args.scope=='zero-mask';guard='socket->state==TCP_STATE_CLOSED'
lines=[r' requires \valid_read(&socket->state);',r' requires \initialized(&socket->state);']
for field in ['state','synQueueSize','eventFlags']:lines+=[' requires '+guard+r' ==> \valid(&socket->'+field+');']
for field in ['eventMask','interface','synQueue']:lines+=[' requires '+guard+r' ==> \valid_read(&socket->'+field+');',' requires '+guard+r' ==> \initialized(&socket->'+field+');']
lines+=[' requires '+guard+r' ==> socket->eventMask==0;',' requires '+guard+r' ==> (socket->interface==\null || \object_pointer(socket->interface));',' requires '+guard+r' && socket->interface!=\null ==> \valid_read(&socket->interface->linkState);',' requires '+guard+r' && socket->interface!=\null ==> \initialized(&socket->interface->linkState);',' requires '+guard+r' ==> (socket->synQueue==\null || \object_pointer(socket->synQueue));',r' terminates \true;',r' exits \false;']
region='socket[0 .. ('+guard+'?0:-1)]';reads=['socket->state','backlog']+[region+'.'+field for field in ['eventMask','interface','synQueue']]+[r'socket->interface[0 .. (socket->state==TCP_STATE_CLOSED && socket->interface!=\null?0:-1)].linkState'];lines+=[' assigns \\result,'+','.join(region+'.'+field for field in ['state','synQueueSize','eventFlags'])+' \\from '+','.join(reads+['indirect:'+x for x in reads]+['indirect:socket'])+';',r' ensures \result==(\old(socket->state)==TCP_STATE_CLOSED?NO_ERROR:ERROR_ALREADY_CONNECTED);',r' ensures \old(socket->state)!=TCP_STATE_CLOSED ==> socket->state==\old(socket->state);',r' ensures \old(socket->state)==TCP_STATE_CLOSED ==> socket->state==TCP_STATE_LISTEN;',r' ensures \initialized(&socket->state);',r' ensures \old(socket->state)==TCP_STATE_CLOSED ==> socket->eventFlags==0;',r' ensures \old(socket->state)==TCP_STATE_CLOSED ==> \initialized(&socket->eventFlags);',r' ensures \old(socket->state)==TCP_STATE_CLOSED ==> socket->synQueueSize==((backlog>0?backlog:TCP_DEFAULT_SYN_QUEUE_SIZE)<TCP_MAX_SYN_QUEUE_SIZE?(backlog>0?backlog:TCP_DEFAULT_SYN_QUEUE_SIZE):TCP_MAX_SYN_QUEUE_SIZE);',r' ensures \old(socket->state)==TCP_STATE_CLOSED ==> \initialized(&socket->synQueueSize);']
spec='/*@\n'+'\n'.join(lines)+'\n*/'
for file in ['tcp.c','tcp.h','tcp_misc.c','tcp_misc.h']:
 old=(r/'core'/file).read_text();s=(helper/'view'/file).read_text().replace(str(helper/'view/tcp_misc.h'),'core/tcp_misc.h') if checked and file.startswith('tcp_misc') else old
 if checked and file in ['tcp.c','tcp.h']:
  i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+(spec+'\n' if file=='tcp.c' else '')+s[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s);(view/'core'/file).write_text(s)
# Follow the first include path to socket.h explicitly; Frama-C adds -I. before extra include paths.
for file in ['core/net.h','dhcp/dhcp_client.h','core/socket.h']:
 dest=view/file;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text((r/file).read_text())
redirects=['core/net.h','dhcp/dhcp_client.h','core/socket.h','core/tcp.h','core/tcp_misc.h']
for path in view.rglob('*.[ch]'):
 text=path.read_text()
 for header in redirects:text=text.replace('#include "'+header+'"','#include "'+str(view/header)+'"')
 path.write_text(text)
(view/'profile.h').write_text('#include "'+str(view/'core/net.h')+'"\n#include "'+str(view/'core/tcp_misc.h')+'"\n')
for file in ['tcp.c','tcp_misc.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/'+file;old=subprocess.check_output(a);a[1:1]=['-I'+str(view)];a[-1]=str(view/'core'/file);new=subprocess.check_output(a);assert old==new;v.write_json(w/(file+'.native.json'),{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=r'''Socket socket;NetInterface iface;TcpSynQueueItem opaque;
 socket.state=(TcpState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);TcpState old=socket.state;uint_t backlog=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 if(socket.state==TCP_STATE_CLOSED){socket.interface=&iface;iface.linkState=Frama_C_interval(INT32_MIN,INT32_MAX);socket.eventMask=0;socket.synQueue=&opaque;}
 error_t error=tcpListen(&socket,backlog);
 /*@ assert returned: error==(old==TCP_STATE_CLOSED?NO_ERROR:ERROR_ALREADY_CONNECTED); */
 /*@ assert state: socket.state==(old==TCP_STATE_CLOSED?TCP_STATE_LISTEN:old); */
 /*@ assert flags: old==TCP_STATE_CLOSED ==> socket.eventFlags==0; */
 /*@ assert bounded: old==TCP_STATE_CLOSED ==> 0<socket.synQueueSize<=TCP_MAX_SYN_QUEUE_SIZE; */
 /*@ assert exact_backlog: old==TCP_STATE_CLOSED ==> socket.synQueueSize==((backlog>0?backlog:TCP_DEFAULT_SYN_QUEUE_SIZE)<TCP_MAX_SYN_QUEUE_SIZE?(backlog>0?backlog:TCP_DEFAULT_SYN_QUEUE_SIZE):TCP_MAX_SYN_QUEUE_SIZE); */
 /*@ assert unused_closed: !\initialized(&socket.closedFlag); */
 /*@ assert unused_event: !\initialized(&socket.event); */
 /*@ assert opaque_queue: !\initialized(&opaque.next); */
 Socket fresh;fresh.state=TCP_STATE_CLOSED;fresh.interface=NULL;fresh.eventMask=0;fresh.synQueue=NULL;
 error=tcpListen(&fresh,0);
 /*@ assert default_result: error==NO_ERROR; */
 /*@ assert default_queue: fresh.synQueueSize==TCP_DEFAULT_SYN_QUEUE_SIZE; */
 Socket active;active.state=TCP_STATE_ESTABLISHED;error=tcpListen(&active,UINT32_MAX);
 /*@ assert active_error: error==ERROR_ALREADY_CONNECTED; */
 /*@ assert unused_mask: !\initialized(&active.eventMask); */
 /*@ assert deliberately_false: \false; */
''';entry.write_text('#include "'+str(view/'core/tcp.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'core/tcp.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5' if checked else 'qed';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-no-filter-init','-wp-print','-wp-no-split-switch','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn+',tcpChangeState,tcpUpdateEvents,osSetEvent'
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
a.insert(a.index('-then'),str(view/'core/tcp_misc.c'));ev.insert(ev.index('-main'),str(view/'core/tcp_misc.c'));a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'))|set((helper/'view').glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if checked:
  fam=list(a)
  for flag in ['-wp-fct','-rte-initialized']:fam[fam.index(flag)+1]=fn+',tcpChangeState,tcpUpdateEvents'
  fam[fam.index('-wp-report-json')+1]=str(w/'family/report.json');fam[fam.index('-wp-session')+1]=str(w/'family/session');jobs.append(('family',fam))
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',tcpChangeState,tcpUpdateEvents,proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'tcpChangeState','tcpUpdateEvents','osSetEvent','proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
