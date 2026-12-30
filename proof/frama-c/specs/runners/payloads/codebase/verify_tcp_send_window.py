"""Investigate TCP send-window updates with guarded fields and actual timer/clock bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline',action='store_true');p.add_argument('--baseline-tree',type=pathlib.Path);p.add_argument('--modular',action='store_true');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='tcpUpdateSendWindow';view=w/'view';view.mkdir();window='(uint32_t)((uint32_t)segment->window << socket->sndWndShift)'
seq='((int32_t)(uint32_t)(segment->seqNum-socket->sndWl1)>=0)'
ack='((int32_t)(uint32_t)(segment->ackNum-socket->sndWl2)>=0)'
same='(segment->seqNum==socket->sndWl1 && segment->ackNum==socket->sndWl2)'
progress='(!'+same+' && '+seq+' && '+ack+')'
readwnd='('+same+' || ('+progress+' && '+window+'==0))'
active='(('+same+' && '+window+'>socket->sndWnd) || '+progress+')'
persist='('+progress+' && '+window+'==0 && socket->sndWnd!=0)'
requirements=[]
def read(field,guard='1'):
 requirements.extend([' requires '+guard+' ==> \\valid_read(&'+field+');',' requires '+guard+' ==> \\initialized(&'+field+');'])
for field in ['segment->window','socket->sndWndShift','segment->seqNum','socket->sndWl1']:read(field)
requirements.append(' requires socket->sndWndShift<32;')
for field in ['segment->ackNum','socket->sndWl2']:read(field,seq)
read('socket->sndWnd',readwnd);read('socket->maxSndWnd',active);read('systemTicks',persist)
written=['sndWnd','sndWl1','sndWl2','maxSndWnd']
timer=['wndProbeCount','wndProbeInterval','persistTimer.startTime','persistTimer.interval','persistTimer.running']
for fields,guard in [(written,active),(timer,persist)]:
 for field in fields:requirements.append(' requires '+guard+' ==> \\valid(&socket->'+field+');')
def region(field,guard):return '(&'+field+')[0 .. (\\at('+guard+',Pre) ? 0 : -1)]'
reads=['segment->window','socket->sndWndShift','segment->seqNum','socket->sndWl1']+[region(field,seq) for field in ['segment->ackNum','socket->sndWl2']]+[region('socket->sndWnd',readwnd),region('socket->maxSndWnd',active),region('systemTicks',persist)]
deps=','.join(reads+['indirect:'+x for x in reads]+['indirect:socket','indirect:segment'])
frames=[' assigns '+region('socket->'+field,guard)+' \\from '+deps+';' for fields,guard in [(written,active),(timer,persist)] for field in fields]
posts=[' ensures \\old('+active+') ==> socket->sndWnd==\\old('+window+');',' ensures \\old('+active+') ==> socket->maxSndWnd==\\max(\\old(socket->maxSndWnd),\\old('+window+'));']
for fields,guard in [(written,active),(timer,persist)]:
 for field in fields:posts.append(' ensures \\old('+guard+') ==> \\initialized(&socket->'+field+');')
posts+=[' ensures \\old('+persist+') ==> socket->wndProbeCount==0 && socket->wndProbeInterval==TCP_DEFAULT_PROBE_INTERVAL && socket->persistTimer.interval==TCP_DEFAULT_PROBE_INTERVAL && socket->persistTimer.running==TRUE;']
spec='/*@\n'+'\n'.join(requirements+[' terminates \\true;',' exits \\false;']+frames+posts)+'\n*/'
def strip_contract(s,signature):
 i=s.index(signature);start=s.rfind('/*@',0,i);end=s.index('*/',start)+2
 assert s[end:i].strip() in ['', '#endif']
 if s[end:i].strip()=='#endif':
  guard=s.rfind('#if',0,start);assert s[guard:start].strip()=='#if defined(_OS_PORT_NONE_H)';start=guard;end=i
 out=s[:start]+s[end:];assert v.verify.tokens(s)==v.verify.tokens(out)
 return out
for file in ['core/tcp_misc.c','core/tcp_misc.h']:
 old=((args.baseline_tree.resolve() if args.baseline and args.baseline_tree else r)/file).read_text();s=old
 if not args.baseline:
  i=s.index('void '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
 if not args.modular:s=strip_contract(s,'void tcpStartPersistTimer(')
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"')
 s=s.replace('#include "core/net_misc.h"',f'#include "{view/"net_misc.h"}"')
 (view/pathlib.Path(file).name).write_text(s)
for file in ['core/net_misc.c','core/net_misc.h']:
 old=(r/file).read_text();s=old if args.modular else strip_contract(old,'void netStartTimer(')
 if file.endswith('.c'):s=s.replace('#include "core/net_misc.h"',f'#include "{view/"net_misc.h"}"')
 (view/pathlib.Path(file).name).write_text(s)
(view/'core').mkdir()
for name in ['tcp_misc.h','net_misc.h']:(view/'core'/name).write_text((view/name).read_text())
# Redirect the first net.h include as well: Frama-C adds its current-directory
# include ahead of cpp-extra-args, so -I alone cannot intercept net_misc.h.
net=(r/'core/net.h').read_text();(view/'net.h').write_text(net.replace('#include "core/net_misc.h"',f'#include "{view/"net_misc.h"}"'))
for name in ['tcp_misc.c','net_misc.c']:
 source=(view/name).read_text().replace('#include "core/net.h"',f'#include "{view/"net.h"}"')
 source=source.replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"')
 (view/name).write_text(source)
clock=r/'proof/frama-c/models/snmp_boot_clock.h';clockview=view/'clock.h';s=clock.read_text();i=s.index('systime_t osGetSystemTime(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();stripped=s[:start]+s[end:];assert v.verify.tokens(s)==v.verify.tokens(stripped);clockview.write_text(s if args.modular else stripped)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]='core/tcp_misc.c';old=subprocess.check_output(native,cwd=r);native[-1]=str(view/'tcp_misc.c');native.insert(1,'-I'+str(view));new=subprocess.check_output(native,cwd=r);assert old==new;assert any(x['name']==fn for x in inventory.definitions(new.decode()));v.write_json(w/'native.json',{'preprocessing_identical':True,'enabled_body_present':True,'sha256':hashlib.sha256(new).hexdigest()});a=list(native);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,cwd=r).decode();(w/'native-macros.txt').write_text(macros);assert '#define TCP_SUPPORT ENABLED' in macros and '#define TCP_TRACE_LEVEL 0' in macros and '#define TCP_WINDOW_SCALE_SUPPORT ENABLED' in macros
entry=w/'entry.c';entry.write_text(f'''#include "{view/'tcp_misc.c'}"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {{
 Socket s;TcpHeader h;
 s.sndWndShift=0;s.sndWl1=1;h.seqNum=0;h.window=123;
 {fn}(&s,&h);
 /*@ assert stale: !\\initialized(&s.sndWnd) && !\\initialized(&s.sndWl2); */
 static const Socket readonly={{.sndWndShift=0,.sndWl1=1}};
 {fn}((Socket *)&readonly,&h);
 /*@ assert readonly_unchanged: readonly.sndWl1==1; */
 s.sndWndShift=31;s.sndWl1=0;s.sndWl2=0;s.sndWnd=UINT32_MAX;h.seqNum=0;h.ackNum=0;h.window=2;
 {fn}(&s,&h);
 /*@ assert equal_smaller: s.sndWnd==UINT32_MAX && !\\initialized(&s.maxSndWnd); */
 s.sndWnd=1;s.maxSndWnd=17;h.seqNum=1;systemTicks=UINT32_MAX;
 {fn}(&s,&h);
 /*@ assert persist: s.sndWnd==0 && s.maxSndWnd==17 && s.wndProbeCount==0 && s.persistTimer.running==TRUE && s.persistTimer.interval==TCP_DEFAULT_PROBE_INTERVAL; */
 s.sndWndShift=(uint8_t)Frama_C_interval(0,31);
 s.sndWl1=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);s.sndWl2=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 s.sndWnd=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);s.maxSndWnd=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 h.window=(uint16_t)Frama_C_interval(0,UINT16_MAX);h.seqNum=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);h.ackNum=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint32_t previous_max=s.maxSndWnd;
 {fn}(&s,&h);
 /*@ assert monotone: s.maxSndWnd>=previous_max; */
 /*@ assert deliberately_false: \\false; */
}}
'''.replace('\\\\','\\'))
src=target/'command.txt';a=shlex.split(src.read_text());a[a.index('core/net.c')]=str(view/'tcp_misc.c');a=[x.replace('-I.','-I'+str(view)+' -I.')+' -include '+str(clockview) if x.startswith('-cpp-extra-args=') else x for x in a];a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')];a.insert(a.index('-then'),str(view/'net_misc.c'))
if not args.modular:a[a.index('-then'):a.index('-then')]=['-inline-calls','tcpStartPersistTimer,netStartTimer,osGetSystemTime']
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-alias-vars','systemTicks','-wp-print']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x.replace('-I.','-I'+str(view)+' -I.')+' -include '+str(clockview) if x.startswith('-cpp-extra-args=') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c']
ev.insert(ev.index('-main'),str(view/'net_misc.c'))
if not args.modular:ev[ev.index('-main'):ev.index('-main')]=['-inline-calls','tcpStartPersistTimer,netStartTimer,osGetSystemTime']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];extra={src,eva_src,entry,pathlib.Path(__file__),clock,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.rglob('*.[ch]'));
if args.baseline and args.baseline_tree:extra|={args.baseline_tree.resolve()/file for file in ['core/tcp_misc.c','core/tcp_misc.h']}
before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if not args.baseline:
  helper=[x.replace(str(clockview),str(clock)) if x.startswith('-cpp-extra-args=') else x for x in a]
  if '-inline-calls' in helper:i=helper.index('-inline-calls');del helper[i:i+2]
  for flag in ['-wp-fct','-rte-initialized']:helper[helper.index(flag)+1]='osGetSystemTime'
  helper[helper.index('-wp-report-json')+1]=str(w/'helper/report.json');helper[helper.index('-wp-session')+1]=str(w/'helper/session');jobs.append(('helper',helper))
  c=['-no-eva']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'osGetSystemTime','proofEvaGeneratedEntry']];v.write_json(w/mode/'result.json',{'checks':rs});print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
