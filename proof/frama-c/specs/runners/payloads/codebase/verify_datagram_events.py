'''Check zero-mask UDP and raw-socket event updates with actual bodies.'''
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','zero-mask'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';(view/'core').mkdir(parents=True);target=run/'core__net.c/netSetMacAddr';profile=target.parent;functions=['udpUpdateEvents','rawSocketUpdateEvents'];checked=args.scope=='zero-mask'
spec=r'''/*@
 requires \valid(&socket->eventFlags);
 requires \valid_read(&socket->eventMask);
 requires \initialized(&socket->eventMask);
 requires socket->eventMask==0;
 requires \valid_read(&socket->interface);
 requires \initialized(&socket->interface);
 requires socket->interface==\null || \object_pointer(socket->interface);
 requires socket->interface!=\null ==> \valid_read(&socket->interface->linkState);
 requires socket->interface!=\null ==> \initialized(&socket->interface->linkState);
 requires \valid_read(&socket->receiveQueue);
 requires \initialized(&socket->receiveQueue);
 requires socket->receiveQueue==\null || \object_pointer(socket->receiveQueue);
 terminates \true;
 exits \false;
 assigns socket->eventFlags \from socket->eventMask,socket->interface,socket->receiveQueue,socket->interface[0 .. (socket->interface!=\null?0:-1)].linkState,indirect:socket,indirect:socket->eventMask,indirect:socket->interface,indirect:socket->receiveQueue,indirect:socket->interface[0 .. (socket->interface!=\null?0:-1)].linkState;
 ensures socket->eventFlags==0;
 ensures \initialized(&socket->eventFlags);
*/'''
for stem,fn in [('udp','udpUpdateEvents'),('raw_socket','rawSocketUpdateEvents')]:
 for ext in ['.c','.h']:
  file=stem+ext;old=(r/'core'/file).read_text();s=old
  if checked:
   i=s.index('void '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+(spec+'\n' if ext=='.c' else '')+s[i:]
   if ext=='.c':
    i=s.index('void '+fn+'(');k=s.index('{',s.index('   if(socket->eventFlags)',i))+1;s=s[:k]+'\n'+r'      /*@ assert scope_no_signal: \false; */'+s[k:]
  assert v.verify.tokens(old)==v.verify.tokens(s);(view/'core'/file).write_text(s)
for file in ['core/net.h','dhcp/dhcp_client.h']:
 dest=view/file;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text((r/file).read_text())
redirects=['core/net.h','dhcp/dhcp_client.h','core/udp.h','core/raw_socket.h']
for path in view.rglob('*.[ch]'):
 text=path.read_text()
 for header in redirects:text=text.replace('#include "'+header+'"','#include "'+str(view/header)+'"')
 path.write_text(text)
(view/'profile.h').write_text('#include "'+str(view/'core/net.h')+'"\n#include "'+str(view/'core/udp.h')+'"\n#include "'+str(view/'core/raw_socket.h')+'"\n')
for file in ['udp.c','raw_socket.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/'+file;old=subprocess.check_output(a);a[-1]=str(view/'core'/file);new=subprocess.check_output(a);assert old==new;v.write_json(w/(file+'.native.json'),{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=''
for index,fn in enumerate(functions):
 name='s'+str(index);body+='Socket '+name+';'+name+'.interface=NULL;'+name+'.receiveQueue=NULL;'+name+'.eventMask=0;'+fn+'(&'+name+');\n';body+=' /*@ assert flags_'+name+': '+name+'.eventFlags==0; */\n'
 for field in ['event','userEvent','state']:body+=' /*@ assert unused_'+name+'_'+field+r': !\initialized(&'+name+'.'+field+'); */\n'
 name='a'+str(index);body+='Socket '+name+';NetInterface iface'+str(index)+';SocketQueueItem opaque'+str(index)+';'+name+'.interface=&iface'+str(index)+';iface'+str(index)+'.linkState=Frama_C_interval(INT32_MIN,INT32_MAX);'+name+'.receiveQueue=&opaque'+str(index)+';'+name+'.eventMask=0;'+fn+'(&'+name+');\n';body+=' /*@ assert flags_'+name+': '+name+'.eventFlags==0; */\n';body+=' /*@ assert opaque_'+name+r': !\initialized(&opaque'+str(index)+'.next); */\n';body+=' /*@ assert user_'+name+r': !\initialized(&'+name+'.userEvent); */\n'
body+=r' /*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'core/udp.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\n_Static_assert(UDP_SUPPORT==ENABLED && RAW_SOCKET_SUPPORT==ENABLED,"Both event backends enabled");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'core/udp.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')];a.insert(a.index('-then'),str(view/'core/raw_socket.c'));selected=','.join(functions)
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=selected
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5' if checked else 'qed';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c']
ev.insert(ev.index('-main'),str(view/'core/raw_socket.c'))
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=selected
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all'];a=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x+' -include '+str(view/'profile.h') if x.startswith('-cpp-extra-args=') else x for x in ev];extra={pathlib.Path(__file__),entry,wp_src,eva_src,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if checked:
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=selected+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c));c=list(c);c[c.index('-wp-fct')+1]=selected;c[c.index('-wp-report-json')+1]=str(w/'target-only/report.json');c[c.index('-wp-session')+1]=str(w/'target-only/session');c[c.index('-report-csv')+1]=str(w/'target-only/properties.csv');jobs.append(('target-only',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in functions+['proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),collections.Counter(x['function'] for x in g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
