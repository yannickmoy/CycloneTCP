"""Investigate TCP sequence acceptability, full-width modular length arithmetic and conditional acknowledgment."""
import argparse,pathlib,json,sys,shlex,re,subprocess,hashlib,csv,collections,shutil
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--scope',choices=['baseline','general','no-send'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;fn='tcpCheckSeqNum';view=w/'view';view.mkdir()
hi='(uint32_t)(socket->rcvNxt+socket->rcvWnd)'
point='((int32_t)(uint32_t)(segment->seqNum-socket->rcvNxt)>=0 && (int32_t)(uint32_t)(segment->seqNum-'+hi+')<0)'
last='(size_t)((size_t)((size_t)segment->seqNum+length)-1)'
endpoint='((int32_t)(size_t)('+last+'-socket->rcvNxt)>=0 && (int32_t)(size_t)('+last+'-'+hi+')<0)'
acceptable='((length==0 && (socket->rcvWnd==0 ? segment->seqNum==socket->rcvNxt : '+point+')) || (length!=0 && socket->rcvWnd!=0 && ('+point+' || '+endpoint+')))'
readseq='(length==0 || socket->rcvWnd!=0)';send='(!'+acceptable+' && (segment->flags&TCP_FLAG_RST)==0)'
lines=[r' requires \valid_read(&socket->rcvWnd);',r' requires \initialized(&socket->rcvWnd);']
for field,guard in [('segment->seqNum',readseq),('socket->rcvNxt',readseq),('segment->flags','!'+acceptable)]:
 lines+=[' requires '+guard+' ==> \\valid_read(&'+field+');',' requires '+guard+' ==> \\initialized(&'+field+');']
if args.scope=='no-send':lines+=[' requires !'+acceptable+' ==> (segment->flags&TCP_FLAG_RST)!=0;']
else:
 for field in ['socket->sndNxt','socket->rcvNxt']:lines+=[' requires '+send+' ==> \\valid_read(&'+field+');',' requires '+send+' ==> \\initialized(&'+field+');']
lines+=[' terminates \\true;',' exits \\false;',' ensures \\result==(\\old('+acceptable+')?NO_ERROR:ERROR_FAILURE);']
if args.scope=='no-send':
 reads=['socket->rcvWnd','length','segment->seqNum','socket->rcvNxt','segment->flags'] # Conservative field dependencies; read requirements remain guarded.
 lines+=[' assigns \\result \\from '+','.join(reads+['indirect:'+x for x in reads]+['indirect:segment','indirect:socket'])+';']
spec='/*@\n'+'\n'.join(lines)+'\n*/'
for file in ['tcp_misc.c','tcp_misc.h']:
 original=(r/'core'/file).read_text();s=original
 if args.scope!='baseline':
  i=s.index('error_t '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();s=s[:start]+spec+'\n'+s[i:]
 if args.scope=='no-send' and file=='tcp_misc.c':
  mark='         tcpSendSegment(socket, TCP_FLAG_ACK, socket->sndNxt, socket->rcvNxt,';k=s.index(mark,s.index('error_t '+fn+'('));s=s[:k]+r'         /*@ assert scope_no_send: \false; */'+'\n'+s[k:]
 assert v.verify.tokens(original)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"')
 (view/file).write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]='core/tcp_misc.c';old=subprocess.check_output(native,cwd=r);native[-1]=str(view/'tcp_misc.c');new=subprocess.check_output(native,cwd=r);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=r"""Socket socket;TcpHeader segment;error_t e;
 socket.rcvWnd=0;socket.rcvNxt=UINT32_MAX;segment.seqNum=UINT32_MAX;e=tcpCheckSeqNum(&socket,&segment,0);/*@ assert empty_match: e==NO_ERROR; */
 Socket zero;TcpHeader reset;zero.rcvWnd=0;reset.flags=TCP_FLAG_RST;
 size_t nonzero=(size_t)Frama_C_unsigned_long_long_interval(1,SIZE_MAX);e=tcpCheckSeqNum(&zero,&reset,nonzero);/*@ assert zero_window: e==ERROR_FAILURE; */
 /*@ assert unused_next: !\initialized(&zero.rcvNxt); */
 /*@ assert unused_sequence: !\initialized(&reset.seqNum); */
 socket.rcvWnd=4;socket.rcvNxt=UINT32_MAX-1;segment.seqNum=0;e=tcpCheckSeqNum(&socket,&segment,0);/*@ assert wrapped: e==NO_ERROR; */
 socket.rcvWnd=8;socket.rcvNxt=10;segment.seqNum=5;e=tcpCheckSeqNum(&socket,&segment,8);/*@ assert last_byte: e==NO_ERROR; */
 socket.rcvWnd=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);socket.rcvNxt=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);segment.seqNum=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);segment.flags=TCP_FLAG_RST;
 size_t length=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);e=tcpCheckSeqNum(&socket,&segment,length);/*@ assert status: e==NO_ERROR || e==ERROR_FAILURE; */
"""
if args.scope!='no-send':body+=' socket.rcvWnd=0;socket.rcvNxt=0;socket.sndNxt=0;segment.flags=0;segment.seqNum=0;e=tcpCheckSeqNum(&socket,&segment,1);\n'
body+=r'/*@ assert deliberately_false: \false; */';entry.write_text('#include "'+str(view/'tcp_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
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
   rs=[x for x in csv.DictReader((w/'eva/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'tcpSendResetSegment','tcpSendSegment','proofEvaGeneratedEntry']];v.write_json(w/'eva/result.json',{'checks':rs});print('Eva',collections.Counter(x['status'] for x in rs),flush=True)
 if (w/'independent/report.json').exists():
  g=json.load((w/'independent/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'independent/command.log').read_text())==[str(len(g))];assert any('_assert_rte' in x['goal'] for x in g);v.write_json(w/'independent/result.json',{'goals':g,'accepted_general':False});print(args.scope,sum(x['passed'] for x in g),len(g),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
 if args.scope=='no-send' and (w/'combined/report.json').exists():
  g=json.load((w/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'combined/command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((w/'combined/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'tcpSendResetSegment','tcpSendSegment','proofEvaGeneratedEntry']];v.write_json(w/'combined/result.json',{'goals':g,'checks':rs});print('Combined',sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
