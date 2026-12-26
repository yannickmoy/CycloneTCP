"""Supplemental local and global-header callers for TCP sequence acceptability."""
import argparse,pathlib,json,sys,subprocess,re,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--mode',choices=['all','local_target_only','global_header'],default='all');args=p.parse_args();run=args.run.resolve();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();fn='tcpCheckSeqNum'
for mode in (['local_target_only','global_header'] if args.mode=='all' else [args.mode]):
 d=w/mode;d.mkdir();(d/'eva').mkdir();(d/'combined').mkdir();entry=d/'entry.c';s=(proof/'entry.c').read_text()
 if mode=='global_header':s=s.replace('void proofEvaGeneratedEntry(void) {','static TcpHeader segment,reset;\nvoid proofEvaGeneratedEntry(void) {').replace('Socket socket;TcpHeader segment;error_t e;','Socket socket;error_t e;').replace('Socket zero;TcpHeader reset;','Socket zero;')
 if mode=='global_header':s=s.replace(r' /*@ assert unused_sequence: !\initialized(&reset.seqNum); */','') # Static storage initializes this field; the local-header caller retains the uninitialized check.
 entry.write_text(s);src=proof/'combined/command.json';a=json.load(src.open());a=[str(entry) if x==str(proof/'entry.c') else x.replace(str(proof/'eva'),str(d/'eva')).replace(str(proof/'combined'),str(d/'combined')) for x in a]
 if mode=='local_target_only':a[a.index('-wp-fct')+1]=fn
 extra={src,proof/'entry.c',entry,pathlib.Path(__file__),run/'why3.conf',run/'run-inputs.json',run/'core__net.c/config/net_config.h'}|set((proof/'view').glob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
 if (d/'combined/report.json').exists():
  g=json.load((d/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((d/'combined/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'tcpSendSegment','proofEvaGeneratedEntry']];v.write_json(d/'result.json',{'goals':g,'checks':rs});print(mode,sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
 else:print(mode,status,flush=True)
