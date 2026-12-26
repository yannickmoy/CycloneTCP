"""Investigate SACK updates without changing executable source or libc models."""
import argparse, pathlib, sys, json, shlex, re, subprocess, collections, csv, hashlib
r=pathlib.Path.cwd(); b=r/'proof/frama-c/codebase'; sys.path.insert(0,str(b))
import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--run',type=pathlib.Path,required=True)
p.add_argument('--out',type=pathlib.Path,required=True)
p.add_argument('--scope',choices=['baseline','general','no-op','no-copy'],required=True)
args=p.parse_args(); run=args.run.resolve(); w=args.out.resolve(); w.mkdir()
target=run/'core__net.c/netSetMacAddr'; profile=target.parent
fn='tcpUpdateSackBlocks'; view=w/'view'; view.mkdir()
active='(socket->sackBlockCount>0 || (int32_t)(uint32_t)(*leftEdge-socket->rcvNxt)>0)'
lines=[r' requires \valid_read(&socket->sackBlockCount) && \initialized(&socket->sackBlockCount);',
 r' requires \valid_read(&socket->rcvNxt) && \initialized(&socket->rcvNxt);',
 r' requires \valid_read(leftEdge) && \initialized(leftEdge);',
 r' requires socket->sackBlockCount<=TCP_MAX_SACK_BLOCKS;']
if args.scope=='no-copy':
 lines += [r' requires socket->sackBlockCount>0 ==> \valid_read(rightEdge);',r' requires socket->sackBlockCount>0 ==> \initialized(rightEdge);',r' requires \forall integer j; 0<=j<socket->sackBlockCount ==> \valid_read(&socket->sackBlock[j].leftEdge);',r' requires \forall integer j; 0<=j<socket->sackBlockCount ==> \initialized(&socket->sackBlock[j].leftEdge);',r' requires \forall integer j; 0<=j<socket->sackBlockCount && (int32_t)(uint32_t)(*rightEdge-socket->sackBlock[j].leftEdge)>=0 ==> \valid_read(&socket->sackBlock[j].rightEdge);',r' requires \forall integer j; 0<=j<socket->sackBlockCount && (int32_t)(uint32_t)(*rightEdge-socket->sackBlock[j].leftEdge)>=0 ==> \initialized(&socket->sackBlock[j].rightEdge);',r' requires \forall integer j; 0<=j<socket->sackBlockCount ==> ((int32_t)(uint32_t)(*rightEdge-socket->sackBlock[j].leftEdge)<0 || (int32_t)(uint32_t)(*leftEdge-socket->sackBlock[j].rightEdge)>0);',r' requires (int32_t)(uint32_t)(*leftEdge-socket->rcvNxt)<=0;',r' assigns \nothing;']
elif args.scope=='no-op':
 lines += [r' requires socket->sackBlockCount==0;',
 r' requires (int32_t)(uint32_t)(*leftEdge-socket->rcvNxt)<=0;',r' assigns \nothing;']
else:
 lines += [' requires '+active+r' ==> (\valid(&socket->sackBlockCount) && \valid(socket->sackBlock+(0 .. TCP_MAX_SACK_BLOCKS-1)));',
 ' requires '+active+r' ==> \initialized(socket->sackBlock+(0 .. TCP_MAX_SACK_BLOCKS-1));',
 ' requires '+active+r' ==> (\valid_read(rightEdge) && \initialized(rightEdge));',
 r' requires socket->sackBlockCount>0 ==> (\valid(leftEdge) && \valid(rightEdge));',
 r' requires socket->sackBlockCount>0 ==> (\separated(&socket->sackBlockCount,leftEdge) && \separated(&socket->sackBlockCount,rightEdge));',
 r' assigns leftEdge[0 .. (\at(socket->sackBlockCount,Pre)>0?0:-1)], rightEdge[0 .. (\at(socket->sackBlockCount,Pre)>0?0:-1)], (&socket->sackBlockCount)[0 .. (\at('+active+r',Pre)?0:-1)], socket->sackBlock[0 .. (\at('+active+r',Pre)?TCP_MAX_SACK_BLOCKS-1:-1)];']
lines[-1:-1] = [r' terminates \true;',r' exits \false;']
lines += [r' ensures count: socket->sackBlockCount<=TCP_MAX_SACK_BLOCKS;']
spec='/*@\n'+'\n'.join(lines)+'\n*/'
for name in ['tcp_misc.c','tcp_misc.h']:
 original=(r/'core'/name).read_text(); s=original; i=s.index('void '+fn+'(')
 if args.scope!='baseline':
  if name.endswith('.c'):
   start=s.rfind('/*@',0,i); end=s.index('*/',start)+2
   assert not s[end:i].strip(); s=s[:start]+spec+'\n'+s[i:]
  else: s=s[:i]+spec+'\n'+s[i:]
 if args.scope!='baseline' and name.endswith('.c'):
  i=s.index('void '+fn+'('); start=s.index('/*@',i); end=s.index('*/',start)+2
  if args.scope=='no-copy':
   inv=r'/*@ loop invariant 0<=i<=socket->sackBlockCount<=TCP_MAX_SACK_BLOCKS; loop invariant \initialized(&i); loop assigns i; loop variant socket->sackBlockCount-i; */'
  elif args.scope=='no-op':
   inv=r'/*@ loop invariant socket->sackBlockCount==0; loop assigns i; loop variant 0; */'
  else:
   inv=r'''/*@
 loop invariant bounds: 0<=i<=socket->sackBlockCount<=\at(socket->sackBlockCount,Pre)<=TCP_MAX_SACK_BLOCKS;
 loop invariant \initialized(&i) && \initialized(&socket->sackBlockCount) && \initialized(leftEdge) && \initialized(&socket->rcvNxt);
 loop invariant \at('''+active+r''',Pre) ==> (\initialized(rightEdge) && \initialized(socket->sackBlock+(0 .. TCP_MAX_SACK_BLOCKS-1)));
 loop assigns i,leftEdge[0 .. (\at(socket->sackBlockCount,Pre)>0?0:-1)],rightEdge[0 .. (\at(socket->sackBlockCount,Pre)>0?0:-1)],(&socket->sackBlockCount)[0 .. (\at(socket->sackBlockCount,Pre)>0?0:-1)],socket->sackBlock[0 .. (\at(socket->sackBlockCount,Pre)>0?TCP_MAX_SACK_BLOCKS-1:-1)];
 loop variant socket->sackBlockCount-i;
 */'''
  s=s[:start]+inv+s[end:]
  if args.scope in ['no-op','no-copy']:
   loop_marker=('      //Find each block','scope_empty_loop') if args.scope=='no-op' else ('         //Merge blocks','scope_no_merge')
   for marker,label in [loop_marker,('      //Make room for the new non-contiguous block','scope_no_insert')]:
    k=s.index(marker,i); s=s[:k]+'      /*@ assert '+label+r': \false; */'+'\n'+s[k:]
 assert v.verify.tokens(original)==v.verify.tokens(s)
 if name.endswith('.c'):s=s.replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"')
 (view/name).write_text(s)
native=shlex.split((profile/'native-command.txt').read_text()); native.remove('-fsyntax-only'); native[1:1]=['-E','-P']
native[-1]='core/tcp_misc.c'; old=subprocess.check_output(native,cwd=r)
native[-1]=str(view/'tcp_misc.c'); new=subprocess.check_output(native,cwd=r)
assert old==new
v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c'
body=r'''Socket socket; socket.sackBlockCount=0;socket.rcvNxt=9;uint32_t left=9;
'''
if args.scope in ['no-op','no-copy']:
 body+=r'''tcpUpdateSackBlocks(&socket,&left,0);
 /*@ assert still_empty: socket.sackBlockCount==0; */
 /*@ assert unused_blocks: !\initialized(&socket.sackBlock[0].leftEdge); */
 static const Socket ro={.sackBlockCount=0,.rcvNxt=UINT32_MAX};
 static const uint32_t roleft=UINT32_MAX;
 tcpUpdateSackBlocks((Socket *)&ro,(uint32_t *)&roleft,0);
'''
else:
 body+=r'''uint32_t right=20;
 /*@ loop invariant 0<=j<=TCP_MAX_SACK_BLOCKS;
 loop invariant \initialized(socket.sackBlock+(0 .. j-1));
 loop assigns j,socket.sackBlock[0 .. TCP_MAX_SACK_BLOCKS-1],Frama_C_entropy_source;
 loop variant TCP_MAX_SACK_BLOCKS-j; */
 for(uint_t j=0;j<TCP_MAX_SACK_BLOCKS;j++){
 socket.sackBlock[j].leftEdge=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 socket.sackBlock[j].rightEdge=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 }
 socket.sackBlockCount=(uint_t)Frama_C_interval(0,TCP_MAX_SACK_BLOCKS);
 socket.rcvNxt=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 left=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 right=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 tcpUpdateSackBlocks(&socket,&left,&right);
 /*@ assert count_bound: socket.sackBlockCount<=TCP_MAX_SACK_BLOCKS; */
'''
if args.scope=='no-copy':
 body+=r"""uint32_t right=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 left=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);socket.rcvNxt=left;
 /*@ loop invariant 0<=j<=TCP_MAX_SACK_BLOCKS;
 loop invariant \forall integer k; 0<=k<j ==> \initialized(&socket.sackBlock[k].leftEdge);
 loop invariant \forall integer k; 0<=k<j ==> socket.sackBlock[k].leftEdge==(uint32_t)(right+1);
 loop assigns j,socket.sackBlock[0 .. TCP_MAX_SACK_BLOCKS-1].leftEdge;
 loop variant TCP_MAX_SACK_BLOCKS-j; */
 for(uint_t j=0;j<TCP_MAX_SACK_BLOCKS;j++)socket.sackBlock[j].leftEdge=right+1;
 socket.sackBlockCount=(uint_t)Frama_C_interval(1,TCP_MAX_SACK_BLOCKS);
 uint_t oldcount=socket.sackBlockCount;
 tcpUpdateSackBlocks(&socket,&left,&right);
 /*@ assert unchanged_count: socket.sackBlockCount==oldcount; */
 /*@ assert unused_right_fields: !\initialized(&socket.sackBlock[0].rightEdge); */
 """
body+=r'/*@ assert deliberately_false: \false; */'
entry.write_text('#include "'+str(view/'tcp_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'+body+'\n}\n')
wp_src=target/'command.txt'; a=shlex.split(wp_src.read_text())
a[a.index('core/net.c')]=str(view/'tcp_misc.c');a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5'; i=a.index('-wp-strategy');del a[i:i+2]
a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(w/'independent/report.json')
a[a.index('-wp-session')+1]=str(w/'independent/session');a+=['-wp-print']
eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text())
ev=[str(entry) if x.endswith('/entry.c') else x for x in ev]
ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c']
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav')
i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-domains','cvalue,equality','-eva-equality-through-calls','all']
extra={wp_src,eva_src,entry,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'))
before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={}
try:
 jobs=[('eva',ev),('independent',a)]
 if args.scope!='baseline':
  c=['-no-eva','-lib-entry']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print')
  c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry'
  c[c.index('-wp-report-json')+1]=str(w/'combined/report.json')
  c[c.index('-wp-session')+1]=str(w/'combined/session')
  c+=['-then','-report','-report-csv',str(w/'combined/properties.csv')]
  jobs.append(('combined',ev+['-then']+c))
 for mode,cmd in jobs:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if (w/mode/'properties.csv').exists():
   rs=[x for x in csv.DictReader((w/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']]
   v.write_json(w/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  if (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g
   assert len({(x['goal'],x.get('behavior')) for x in g})==len(g)
   assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))]
   print(args.scope,mode,sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after)
 status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
