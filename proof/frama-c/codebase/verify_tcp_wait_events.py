"""Check NULL/zero-mask TCP event waits against actual no-RTOS event and lock helpers."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections,shutil
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--helper-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','zero-mask'],required=True);args=p.parse_args();run=args.run.resolve();helper=args.helper_run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';view.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='tcpWaitForEvents';checked=args.scope=='zero-mask';nonnull=r'socket!=\null'
lines=[' requires '+nonnull+' ==> eventMask==0;']
for field in ['eventMask','eventFlags','event']:lines+=[' requires '+nonnull+r' ==> \valid(&socket->'+field+');']
tx='(socket->state==TCP_STATE_ESTABLISHED || socket->state==TCP_STATE_CLOSE_WAIT)';rx='(socket->state==TCP_STATE_ESTABLISHED || socket->state==TCP_STATE_FIN_WAIT_1 || socket->state==TCP_STATE_FIN_WAIT_2)'
fields=[('state',None),('interface',None),('sndUser',tx),('sndNxt',tx),('sndUna',tx),('txBufferSize',tx),('rcvUser',rx),('synQueue','socket->state==TCP_STATE_LISTEN'),('netContext',None)]
for field,guard in fields:
 prefix=' requires '+nonnull+(' && '+guard if guard else '')+' ==> ';lines+=[prefix+'\\valid_read(&socket->'+field+');',prefix+'\\initialized(&socket->'+field+');']
lines += [' requires '+nonnull+r' ==> (socket->interface==\null || \object_pointer(socket->interface));',' requires '+nonnull+r' && socket->interface!=\null ==> \valid_read(&socket->interface->linkState);',' requires '+nonnull+r' && socket->interface!=\null ==> \initialized(&socket->interface->linkState);',' requires '+nonnull+r' && socket->state==TCP_STATE_LISTEN ==> (socket->synQueue==\null || \object_pointer(socket->synQueue));',' requires '+nonnull+r' ==> \valid_read(socket->netContext);',r' terminates \true;',r' exits \false;']
region='socket[0 .. ('+nonnull+'?0:-1)]';reads=[region+'.'+field for field,_ in fields]+['eventMask','timeout',r'socket->interface[0 .. (socket!=\null && socket->interface!=\null?0:-1)].linkState'];lines+=[' assigns \\result,'+','.join(region+'.'+field for field in ['eventMask','eventFlags','event'])+' \\from '+','.join(reads+['indirect:'+x for x in reads]+['indirect:socket'])+';',r' ensures \result==0;']
for field in ['eventMask','eventFlags','event']:lines+=[' ensures '+nonnull+' ==> socket->'+field+'==0;',' ensures '+nonnull+r' ==> \initialized(&socket->'+field+');']
spec='/*@\n'+'\n'.join(lines)+'\n*/'
for file in ['tcp_misc.c','tcp_misc.h']:
 old=(r/'core'/file).read_text();s=(helper/'view'/file).read_text().replace(str(helper/'view/tcp_misc.h'),'core/tcp_misc.h') if checked else old
 if checked:
  i=s.index('uint_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"')
 (view/file).write_text(s)
(view/'net.c').write_text((r/'core/net.c').read_text().replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"'))
reset=r"""/*@
 requires \valid(event);
 terminates \true;
 exits \false;
 assigns *event \from indirect:event;
 ensures *event==FALSE;
 ensures \initialized(event);
*/
"""
wait=r"""/*@
 requires \valid(event);
 requires \initialized(event);
 terminates \true;
 exits \false;
 assigns *event,\result \from *event,indirect:*event,indirect:event;
 ensures *event==FALSE;
 ensures \initialized(event);
 ensures \result==(\old(*event)!=0?TRUE:FALSE);
*/
"""
old=(r.parent/'Common/os_port_none.h').read_text();s=old
if checked:
 for proto,contract in [('void osResetEvent(',reset),('bool_t osWaitForEvent(',wait)]:i=s.index(proto);s=s[:i]+contract+s[i:]
assert v.verify.tokens(old)==v.verify.tokens(s);(view/'os_port_none.h').write_text(s)
(view/'os_port.h').write_text((r.parent/'Common/os_port.h').read_text().replace('#include "os_port_none.h"','#include "'+str(view/'os_port_none.h')+'"'))
(view/'common_helpers.h').write_text((r/'proof/frama-c/models/common_helpers.h').read_text().replace('#include "os_port.h"','#include "'+str(view/'os_port.h')+'"'))
for file in ['tcp_misc.c','net.c']:
 a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];a[-1]='core/'+file;old=subprocess.check_output(a);a[-1]=str(view/file);new=subprocess.check_output(a);assert old==new;v.write_json(w/(file+'.native.json'),{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=r"""uint_t mask=(uint_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);systime_t timeout=(systime_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint_t events=tcpWaitForEvents(NULL,mask,timeout);
 /*@ assert null_result: events==0; */
 Socket socket;NetContext context;NetInterface iface;socket.netContext=&context;socket.state=(TcpState)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);socket.interface=&iface;iface.linkState=Frama_C_interval(INT32_MIN,INT32_MAX);socket.synQueue=NULL;
 socket.sndUser=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);socket.sndNxt=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);socket.sndUna=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);socket.txBufferSize=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);socket.rcvUser=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 events=tcpWaitForEvents(&socket,0,timeout);
 /*@ assert zero_result: events==0; */
 /*@ assert zero_mask: socket.eventMask==0; */
 /*@ assert zero_flags: socket.eventFlags==0; */
 /*@ assert reset_event: socket.event==FALSE; */
 /*@ assert untouched_mutex: !\initialized(&context.mutex); */
 /*@ assert untouched_user: !\initialized(&socket.userEvent); */
 Socket partial;partial.state=TCP_STATE_CLOSED;partial.interface=NULL;partial.netContext=&context;
 events=tcpWaitForEvents(&partial,0,UINT32_MAX);
 /*@ assert partial_result: events==0; */
 /*@ assert partial_event: partial.event==FALSE; */
 /*@ assert partial_send_unused: !\initialized(&partial.sndUser); */
 /*@ assert deliberately_false: \false; */
""";entry.write_text('#include "'+str(view/'tcp_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'tcp_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5' if checked else 'qed';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print','-wp-no-split-switch','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn+',tcpUpdateEvents,osResetEvent,osWaitForEvent,netLock,netUnlock,osAcquireMutex,osReleaseMutex'
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
a.insert(a.index('-then'),str(view/'net.c'));ev.insert(ev.index('-main'),str(view/'net.c'))
common=str(r/'proof/frama-c/models/common_helpers.h')
a=[x.replace(common,str(view/'common_helpers.h')) if x.startswith('-cpp-extra-args=') else x for x in a];ev=[x.replace(common,str(view/'common_helpers.h')) if x.startswith('-cpp-extra-args=') else x for x in ev]
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'))|set((helper/'view').glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if checked:
  helpers=list(a)
  for flag in ['-wp-fct','-rte-initialized']:helpers[helpers.index(flag)+1]='osResetEvent,osWaitForEvent,netLock,netUnlock,osAcquireMutex,osReleaseMutex'
  helpers[helpers.index('-wp-report-json')+1]=str(w/'helpers/report.json');helpers[helpers.index('-wp-session')+1]=str(w/'helpers/session');jobs.append(('helpers',helpers))
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',tcpUpdateEvents,proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'tcpUpdateEvents','osResetEvent','osWaitForEvent','netLock','netUnlock','osAcquireMutex','osReleaseMutex','proofEvaGeneratedEntry']];v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
