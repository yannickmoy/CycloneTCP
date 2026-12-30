"""Investigate TCP receive-window arithmetic and the conditional acknowledgment send."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections,shutil
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','general','no-send'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='tcpUpdateReceiveWindow';view=w/'view';view.mkdir();reduction='(uint32_t)((size_t)(socket->rxBufferSize-socket->rcvUser)-socket->rcvWnd)'
next_window='(uint32_t)(socket->rcvWnd+'+reduction+')'
threshold='(socket->rmss<socket->rxBufferSize/2 ? socket->rmss : socket->rxBufferSize/2)'
active='('+next_window+'>='+threshold+')'
send='('+active+' && socket->rcvWnd<'+threshold+')'
lines=[]
for field in ['rxBufferSize','rcvUser','rcvWnd','rmss']:
 lines+=[' requires \\valid_read(&socket->'+field+');',' requires \\initialized(&socket->'+field+');']
lines+=[' requires '+active+' ==> \\valid(&socket->rcvWnd);']
if args.scope=='no-send':lines+=[' requires !'+send+';']
else:
 for field in ['sndNxt','rcvNxt']:lines+=[' requires '+send+' ==> \\valid_read(&socket->'+field+');',' requires '+send+' ==> \\initialized(&socket->'+field+');']
lines+=[' terminates \\true;',' exits \\false;']
if args.scope=='no-send':
 reads=['socket->'+f for f in ['rxBufferSize','rcvUser','rcvWnd','rmss']]
 lines+=[' assigns (&socket->rcvWnd)[0 .. (\\at('+active+',Pre) ? 0 : -1)] \\from '+','.join(reads+['indirect:'+x for x in reads]+['indirect:socket'])+';',' ensures \\old('+active+') ==> socket->rcvWnd==\\old('+next_window+');',' ensures \\initialized(&socket->rcvWnd);']
spec='/*@\n'+'\n'.join(lines)+'\n*/'
for file in ['tcp_misc.c','tcp_misc.h']:
 original=(r/'core'/file).read_text();s=original
 if args.scope!='baseline':
  i=s.index('void '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
 if args.scope=='no-send' and file=='tcp_misc.c':
  mark='         //Debug message\n';k=s.index(mark,s.index('void '+fn+'('));s=s[:k]+r'         /*@ assert scope_no_send: \false; */'+'\n'+s[k:]
 assert v.verify.tokens(original)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"')
 (view/file).write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]='core/tcp_misc.c';old=subprocess.check_output(native,cwd=r);native[-1]=str(view/'tcp_misc.c');new=subprocess.check_output(native,cwd=r);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';s=f'''#include "{view/'tcp_misc.c'}"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {{
 Socket a;a.rxBufferSize=100;a.rcvUser=95;a.rcvWnd=0;a.rmss=10;
 {fn}(&a);
 /*@ assert small: a.rcvWnd==0 && !\\initialized(&a.sndNxt); */
 static const Socket readonly={{.rxBufferSize=100,.rcvUser=95,.rcvWnd=0,.rmss=10}};
 {fn}((Socket *)&readonly);
 /*@ assert readonly_small: readonly.rcvWnd==0; */
 a.rxBufferSize=100;a.rcvUser=5;a.rcvWnd=10;a.rmss=10;
 {fn}(&a);
 /*@ assert grows: a.rcvWnd==95 && !\\initialized(&a.sndNxt); */
 a.rxBufferSize=0;a.rcvUser=1;a.rcvWnd=UINT32_MAX;a.rmss=UINT16_MAX;
 {fn}(&a);
 /*@ assert wrap: a.rcvWnd==UINT32_MAX; */
 a.rxBufferSize=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);a.rcvUser=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);a.rcvWnd=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);a.rmss=(uint16_t)Frama_C_interval(0,UINT16_MAX);
 uint32_t previous=a.rcvWnd;
 uint32_t reduction=(uint32_t)(a.rxBufferSize-a.rcvUser-a.rcvWnd);
 uint32_t next=(uint32_t)(a.rcvWnd+reduction);
 size_t threshold=a.rmss<a.rxBufferSize/2?a.rmss:a.rxBufferSize/2;
 if(next<threshold || a.rcvWnd>=threshold) {{
  {fn}(&a);
  /*@ assert general: a.rcvWnd==(next>=threshold?next:previous); */
 }}
'''
if args.scope in ['baseline','general']:
 s=s.replace(' uint32_t previous=a.rcvWnd;', ' a.sndNxt=0;a.rcvNxt=0;\n uint32_t previous=a.rcvWnd;')
 s+=' a.rxBufferSize=100;a.rcvUser=0;a.rcvWnd=0;a.rmss=10;a.sndNxt=0;a.rcvNxt=0;\n '+fn+'(&a);\n'
s+=' /*@ assert deliberately_false: \\false; */\n}\n';entry.write_text(s.replace('\\\\','\\'))
wp_src=target/'command.txt';a=shlex.split(wp_src.read_text());a[a.index('core/net.c')]=str(view/'tcp_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print','-wp-alias-vars','systemTicks,NET_DEFAULT_TX_ANCILLARY']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if args.scope=='no-send':
  c=['-no-eva']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(w/'combined/report.json');c[c.index('-wp-session')+1]=str(w/'combined/session');c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')];jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if mode=='eva' and (w/'eva/properties.csv').exists():
   rs=[x for x in csv.DictReader((w/'eva/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'tcpSendSegment','proofEvaGeneratedEntry']];v.write_json(w/'eva/result.json',{'checks':rs});print('Eva',collections.Counter(x['status'] for x in rs),flush=True)
 if (w/'independent/report.json').exists():
  g=json.load((w/'independent/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'independent/command.log').read_text())==[str(len(g))];assert any('_assert_rte' in x['goal'] for x in g);v.write_json(w/'independent/result.json',{'goals':g,'accepted_general':False});print(args.scope,sum(x['passed'] for x in g),len(g),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
 if args.scope=='no-send' and (w/'combined/report.json').exists():
  g=json.load((w/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'combined/command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((w/'combined/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'tcpSendSegment','proofEvaGeneratedEntry']];v.write_json(w/'combined/result.json',{'goals':g,'checks':rs});print('Combined',sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
