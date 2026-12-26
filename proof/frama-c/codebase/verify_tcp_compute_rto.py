"""Investigate TCP RTT estimation with guarded fields and the actual no-RTOS clock body."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline',action='store_true');p.add_argument('--baseline-tree',type=pathlib.Path);p.add_argument('--modular',action='store_true');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='tcpComputeRto';view=w/'view';view.mkdir();active='(socket->rttBusy!=0 && (int32_t)(uint32_t)(socket->sndUna-socket->rttSeqNum)>0)'
spec=r'''/*@
 requires \valid_read(&socket->rttBusy);
 requires \initialized(&socket->rttBusy);
 requires socket->rttBusy!=0 ==> \valid_read(&socket->sndUna) && \valid_read(&socket->rttSeqNum);
 requires socket->rttBusy!=0 ==> \initialized(&socket->sndUna) && \initialized(&socket->rttSeqNum);
 requires ACTIVE ==> \valid_read(&socket->rttStartTime);
 requires ACTIVE ==> \initialized(&socket->rttStartTime);
 requires ACTIVE ==> \valid(&socket->srtt) && \valid(&socket->rttvar) && \valid(&socket->rto) && \valid(&socket->rttBusy);
 requires ACTIVE ==> \initialized(&socket->srtt) && \initialized(&socket->rttvar);
 requires ACTIVE ==> \initialized(&systemTicks);
 terminates \true;
 exits \false;
 ensures \result==(\old(ACTIVE) ? TRUE : FALSE);
 behavior inactive:
  assumes !ACTIVE;
  assigns \result \from socket->rttBusy,(&socket->sndUna)[0 .. (socket->rttBusy!=0 ? 0 : -1)],(&socket->rttSeqNum)[0 .. (socket->rttBusy!=0 ? 0 : -1)],indirect:socket;
 behavior update:
  assumes ACTIVE;
  assigns \result,socket->rttBusy \from \nothing;
  assigns socket->srtt,socket->rttvar,socket->rto \from socket->srtt,socket->rttvar,socket->rttStartTime,systemTicks,indirect:socket;
  ensures socket->rttBusy==FALSE;
  ensures \initialized(&socket->srtt) && \initialized(&socket->rttvar) && \initialized(&socket->rto) && \initialized(&socket->rttBusy);
  ensures TCP_MIN_RTO<=socket->rto<=TCP_MAX_RTO;
  ensures \old(socket->srtt)==0 && \old(socket->rttvar)==0 ==> socket->rttvar==socket->srtt/2;
  ensures \old(socket->srtt)!=0 || \old(socket->rttvar)!=0 ==> socket->srtt<=UINT32_MAX/8 && socket->rttvar<=UINT32_MAX/4;
 complete behaviors;
 disjoint behaviors;
*/'''.replace('ACTIVE',active)
# Common conditional frames describe the same inactive/update write sets and
# include the control dependencies computed by From across both behaviors.
spec='\n'.join(line for line in spec.splitlines() if not line.lstrip().startswith('assigns '))
entry_active=r'\at('+active+',Pre)'
seq_sources_list=['(&socket->'+field+')[0 .. (\\at(socket->rttBusy,Pre)!=0 ? 0 : -1)]' for field in ['sndUna','rttSeqNum']]
control=','.join(['indirect:socket','indirect:socket->rttBusy']+['indirect:'+source for source in seq_sources_list])
frames=' assigns \\result \\from '+control+';\n'
frames+=' assigns (&socket->rttBusy)[0 .. ('+entry_active+' ? 0 : -1)] \\from '+control+';\n'
inputs_list=['(&socket->'+field+')[0 .. ('+entry_active+' ? 0 : -1)]' for field in ['srtt','rttvar','rttStartTime']]+['(&systemTicks)[0 .. ('+entry_active+' ? 0 : -1)]']
inputs=','.join(inputs_list)
for field in ['srtt','rttvar','rto']:
 frames+=' assigns (&socket->'+field+')[0 .. ('+entry_active+' ? 0 : -1)] \\from '+inputs+','+','.join('indirect:'+source for source in inputs_list)+','+control+';\n'
spec=spec.replace(' behavior inactive:',frames+' behavior inactive:')
for file in ['core/tcp_misc.c','core/tcp_misc.h']:
 old=((args.baseline_tree.resolve() if args.baseline and args.baseline_tree else r)/file).read_text();s=old
 if not args.baseline:
  i=s.index('bool_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
 assert v.verify.tokens(old)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"')
 (view/pathlib.Path(file).name).write_text(s)
clock=r/'proof/frama-c/models/snmp_boot_clock.h';clockview=view/'clock.h';s=clock.read_text();i=s.index('systime_t osGetSystemTime(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();stripped=s[:start]+s[end:];assert v.verify.tokens(s)==v.verify.tokens(stripped);clockview.write_text(s if args.modular else stripped)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]='core/tcp_misc.c';old=subprocess.check_output(native,cwd=r);native[-1]=str(view/'tcp_misc.c');new=subprocess.check_output(native,cwd=r);assert old==new;assert any(x['name']==fn for x in inventory.definitions(new.decode()));v.write_json(w/'native.json',{'preprocessing_identical':True,'enabled_body_present':True,'sha256':hashlib.sha256(new).hexdigest()});a=list(native);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,cwd=r).decode();(w/'native-macros.txt').write_text(macros);assert '#define TCP_SUPPORT ENABLED' in macros and '#define TCP_TRACE_LEVEL 0' in macros and '#define TCP_MIN_RTO 1000' in macros and '#define TCP_MAX_RTO 60000' in macros
entry=w/'entry.c';entry.write_text(f'''#include "{view/'tcp_misc.c'}"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {{
 Socket s;bool_t result;s.rttBusy=0;
 result={fn}(&s);
 /*@ assert idle: result==FALSE && !\\initialized(&s.sndUna) && !\\initialized(&s.rto); */
 static const Socket readonly_idle={{.rttBusy=0}};
 result={fn}((Socket *)&readonly_idle);
 /*@ assert readonly: result==FALSE; */
 s.rttBusy=-17;s.sndUna=0;s.rttSeqNum=0;
 result={fn}(&s);
 /*@ assert pending: result==FALSE && !\\initialized(&s.rttStartTime) && !\\initialized(&s.rto); */
 s.sndUna=2147483648u;
 result={fn}(&s);
 /*@ assert half_distance: result==FALSE && !\\initialized(&s.rttStartTime) && !\\initialized(&s.srtt); */
 static const Socket readonly_pending={{.rttBusy=-17,.sndUna=0,.rttSeqNum=0}};
 result={fn}((Socket *)&readonly_pending);
 /*@ assert readonly_pending: result==FALSE; */
 s.rttBusy=-1;s.sndUna=0;s.rttSeqNum=UINT32_MAX;s.rttStartTime=UINT32_MAX;s.srtt=0;s.rttvar=0;systemTicks=0;
 result={fn}(&s);
 /*@ assert first: result==TRUE && s.rttBusy==FALSE && s.rttvar==s.srtt/2 && TCP_MIN_RTO<=s.rto<=TCP_MAX_RTO; */
 s.rttBusy=Frama_C_interval(INT32_MIN,INT32_MAX);s.sndUna=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);s.rttSeqNum=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 s.rttStartTime=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);s.srtt=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);s.rttvar=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);s.rto=17;systemTicks=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 result={fn}(&s);
 /*@ assert general: result==FALSE || (s.rttBusy==FALSE && TCP_MIN_RTO<=s.rto<=TCP_MAX_RTO); */
 /*@ assert deliberately_false: result==17; */
}}
''')
src=target/'command.txt';a=shlex.split(src.read_text());a[a.index('core/net.c')]=str(view/'tcp_misc.c');a=[x+' -include '+str(clockview) if x.startswith('-cpp-extra-args=') else x for x in a];a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
if not args.modular:a[a.index('-then'):a.index('-then')]=['-inline-calls','osGetSystemTime']
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-alias-vars','systemTicks','-wp-print']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x+' -include '+str(clockview) if x.startswith('-cpp-extra-args=') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c']
if not args.modular:ev[ev.index('-main'):ev.index('-main')]=['-inline-calls','osGetSystemTime']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];extra={src,eva_src,entry,pathlib.Path(__file__),clock,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));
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
