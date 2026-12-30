"""Partition full-width right edges into four nonoverlap caller contexts; preserve partial blocks and aliases."""
import argparse,pathlib,json,sys,re,csv,collections,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();fn='tcpUpdateSackBlocks'
for name,lo,hi,edge in [('lower',0,0x7ffffffe,0x7fffffff),('middle',0x7fffffff,0x7fffffff,0x80000000),('upper',0x80000000,0xfffffffe,0xffffffff),('wrap',0xffffffff,0xffffffff,0)]:
 d=w/name;d.mkdir();entry=d/'entry.c';entry.write_text('#include "'+str(proof/'view/tcp_misc.c')+'"\n#include <__fc_builtin.h>\nvoid proofEvaGeneratedEntry(void) {\n'+f'''Socket socket;socket.sackBlockCount=(uint_t)Frama_C_interval(1,TCP_MAX_SACK_BLOCKS);
 socket.rcvNxt=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);
 uint32_t right=(uint32_t)Frama_C_unsigned_long_long_interval({lo}ULL,{hi}ULL);
 /*@ loop invariant 0<=j<=TCP_MAX_SACK_BLOCKS;
 loop invariant \\forall integer k; 0<=k<j ==> \\initialized(&socket.sackBlock[k].leftEdge);
 loop invariant \\forall integer k; 0<=k<j ==> socket.sackBlock[k].leftEdge=={edge};
 loop assigns j,socket.sackBlock[0 .. TCP_MAX_SACK_BLOCKS-1].leftEdge;
 loop variant TCP_MAX_SACK_BLOCKS-j; */
 for(uint_t j=0;j<TCP_MAX_SACK_BLOCKS;j++)socket.sackBlock[j].leftEdge={edge}U;
 uint_t before=socket.sackBlockCount;
 tcpUpdateSackBlocks(&socket,&socket.rcvNxt,&right);
 /*@ assert unchanged_count: socket.sackBlockCount==before; */
 /*@ assert unused_right_fields: !\\initialized(&socket.sackBlock[0].rightEdge); */
 /*@ assert deliberately_false: \\false; */
}}\n''')
 a=json.load((proof/'combined/command.json').open());a=[str(entry) if x==str(proof/'entry.c') else x for x in a]
 a=[x.replace(str(proof/'eva'),str(d/'eva')).replace(str(proof/'combined'),str(d/'combined')) for x in a]
 (d/'eva').mkdir();(d/'combined').mkdir();extra={pathlib.Path(__file__),entry,proof/'combined/command.json'}|set((proof/'view').glob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
 try:
  status={}
  try:v.command_run(a,d)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status['failure']=str(e)
  if (d/'combined/report.json').exists():
   g=json.load((d/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((d/'combined/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];status.update(goals=g,checks=rs);print(name,sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
  v.write_json(d/'result.json',status)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
