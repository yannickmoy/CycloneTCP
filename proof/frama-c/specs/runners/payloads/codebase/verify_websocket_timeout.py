"""Verify WebSocket timeout propagation through actual socket/no-RTOS lock bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline-tree',type=pathlib.Path);p.add_argument('--scope',choices=['baseline','general'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';target=run/'web_socket__web_socket.c/webSocketInit';profile=target.parent;fn='webSocketSetTimeout';checked=args.scope=='general';N=r'webSocket!=\null';A='('+N+r' && webSocket->socket!=\null)';own='webSocket[0 .. ('+N+'?0:-1)]';inner='webSocket->socket[0 .. ('+A+'?0:-1)]';dep='indirect:webSocket,indirect:'+own+'.socket'
lines=[' requires '+N+r' ==> \valid(&webSocket->timeout);',' requires '+N+r' ==> \valid_read(&webSocket->socket);',' requires '+N+r' ==> \initialized(&webSocket->socket);',' requires '+N+r' ==> webSocket->socket==\null || \object_pointer(webSocket->socket);',' requires '+A+r' ==> \valid(&webSocket->socket->timeout);',' requires '+A+r' ==> \valid_read(&webSocket->socket->netContext);',' requires '+A+r' ==> \initialized(&webSocket->socket->netContext);',' requires '+A+r' ==> \valid_read(webSocket->socket->netContext);',r' terminates \true;',r' exits \false;',r' assigns \result \from indirect:webSocket;',' assigns '+own+'.timeout \\from timeout,indirect:webSocket;',' assigns '+inner+'.timeout \\from timeout,'+dep+';',r' ensures \result==(webSocket==\null?ERROR_INVALID_PARAMETER:NO_ERROR);',' ensures '+N+' ==> webSocket->timeout==timeout;',' ensures '+N+r' ==> \initialized(&webSocket->timeout);',' ensures '+A+' ==> webSocket->socket->timeout==timeout;',' ensures '+A+r' ==> \initialized(&webSocket->socket->timeout);']
spec='/*@\n'+'\n'.join(lines)+'\n*/\n'
helper=r'''/*@
 requires socket!=\null ==> \valid(&socket->timeout);
 requires socket!=\null ==> \valid_read(&socket->netContext);
 requires socket!=\null ==> \initialized(&socket->netContext);
 requires socket!=\null ==> \valid_read(socket->netContext);
 terminates \true;
 exits \false;
 assigns \result \from indirect:socket;
 assigns socket[0 .. (socket!=\null?0:-1)].timeout \from timeout,indirect:socket;
 ensures \result==(socket==\null?ERROR_INVALID_PARAMETER:NO_ERROR);
 ensures socket!=\null ==> socket->timeout==timeout;
 ensures socket!=\null ==> \initialized(&socket->timeout);
*/
'''
files=['web_socket/web_socket.c','web_socket/web_socket.h','core/socket.c','core/socket.h','core/net.c','core/net.h','dhcp/dhcp_client.h'];redirects=['web_socket/web_socket.h','core/socket.h','core/net.h','dhcp/dhcp_client.h']
for file in files:
 base=args.baseline_tree.resolve()/file if args.scope=='baseline' and args.baseline_tree else r/file;old=(base if base.exists() else r/file).read_text();s=old
 if checked and file in ['web_socket/web_socket.c','web_socket/web_socket.h']:
  i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+s[i:]
 if checked and file=='core/socket.c':
  i=s.index('error_t socketSetTimeout(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert s[end:i].strip()=='#endif';s=s[:start]+helper.rstrip()+s[end:]
 if checked and file=='core/socket.h':
  i=s.index('error_t socketSetTimeout(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2 if start>=0 else 0
  if s[end:i].strip()=='#endif':s=s[:start]+helper.rstrip()+s[end:]
  else:assert not s[s.rfind(';',0,i)+1:i].strip();s=s[:i]+helper+s[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 for header in redirects:s=s.replace('#include "'+header+'"','#include "'+str(view/header)+'"')
 dest=view/file;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(s)
(view/'profile.h').write_text('#include "'+str(view/'core/net.h')+'"\n#include "'+str(view/'web_socket/web_socket.h')+'"\n#include "'+str(r/'proof/frama-c/models/common_helpers.h')+'"\n')
for file in ['web_socket/web_socket.c','core/socket.c','core/net.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]=file;old=subprocess.check_output(a);a[-1]=str(view/file);new=subprocess.check_output(a);assert old==new;v.write_json(w/(pathlib.Path(file).stem+'.native.json'),{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,text=True);(w/'native-macros.txt').write_text(macros);assert '#define WEB_SOCKET_SUPPORT ENABLED' in macros and '#define _OS_PORT_NONE_H' in macros
entry=w/'entry.c';body=r'''NetContext context;Socket socket;WebSocket ws;error_t result;
 systime_t timeout=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 result=webSocketSetTimeout(NULL,timeout);
 /*@ assert null_result: result==ERROR_INVALID_PARAMETER; */
 ws.socket=NULL;result=webSocketSetTimeout(&ws,timeout);
 /*@ assert local: result==NO_ERROR && ws.timeout==timeout; */
 /*@ assert unused: !\initialized(&ws.state); */
 socket.netContext=&context;ws.socket=&socket;result=webSocketSetTimeout(&ws,timeout);
 /*@ assert both: result==NO_ERROR && ws.timeout==timeout && socket.timeout==timeout; */
 /*@ assert partial: !\initialized(&socket.type) && !\initialized(&context.mutex); */
 context.socketTable[0].netContext=&context;ws.socket=&context.socketTable[0];result=webSocketSetTimeout(&ws,timeout);
 /*@ assert embedded: result==NO_ERROR && ws.timeout==timeout && context.socketTable[0].timeout==timeout; */
 /*@ assert context_unused: !\initialized(&context.running); */
 result=socketSetTimeout(NULL,timeout);
 /*@ assert helper_null: result==ERROR_INVALID_PARAMETER; */
 /*@ assert deliberately_false: \false; */
'''
entry.write_text('#include "'+str(view/'web_socket/web_socket.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\n_Static_assert(WEB_SOCKET_SUPPORT==ENABLED,"WebSocket enabled");\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('web_socket/web_socket.c')]=str(view/'web_socket/web_socket.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')];a[a.index('-then'):a.index('-then')]=[str(view/'core/socket.c'),str(view/'core/net.c'),'../Common/os_port_none.c']
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5' if checked else 'qed';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print','-wp-no-split-switch','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/webSocketInit/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c')];ev[ev.index('-main'):ev.index('-main')]=[str(view/'core/socket.c'),str(view/'core/net.c'),'../Common/os_port_none.c'];chain=[fn,'socketSetTimeout','netLock','netUnlock','osAcquireMutex','osReleaseMutex']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=','.join(chain)
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
for command in [a,ev]:
 for i,x in enumerate(command):
  if x.startswith('-cpp-extra-args='):command[i]=x.replace('-include '+str(r/'proof/frama-c/codebase/websocket_init_contracts.h'),'-include '+str(view/'profile.h'))
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if checked:
  helpers=list(a)
  for flag in ['-wp-fct','-rte-initialized']:helpers[helpers.index(flag)+1]=','.join(chain[1:])
  helpers[helpers.index('-wp-report-json')+1]=str(w/'helper/report.json');helpers[helpers.index('-wp-session')+1]=str(w/'helper/session');jobs.append(('helper',helpers))
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=','.join(chain+['proofEvaGeneratedEntry']);c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in chain+['proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
