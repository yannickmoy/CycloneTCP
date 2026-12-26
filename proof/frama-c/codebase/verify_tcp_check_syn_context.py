"""Supplemental local and global-header callers for the checked TCP no-send scope."""
import argparse,pathlib,json,sys,subprocess,re,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();fn='tcpCheckSyn'
for mode in ['partitioned_target_only']:
 d=w/mode;d.mkdir();(d/'eva').mkdir();(d/'combined').mkdir();entry=d/'entry.c';s=(proof/'entry.c').read_text()
 if mode=='global_header':s=s.replace('void proofEvaGeneratedEntry(void) {','static TcpHeader segment;\nvoid proofEvaGeneratedEntry(void) {').replace('TcpHeader segment;error_t e;','error_t e;')
 if mode=='partitioned_target_only':
  first=s.index(' Socket socket;');last=s.index(' static const TcpHeader readonly_segment',first)
  body=' Socket socket;\n'
  for k,(lo,hi) in enumerate([('0','TCP_STATE_LISTEN'),('TCP_STATE_LAST_ACK','TCP_STATE_LAST_ACK'),('TCP_STATE_CLOSING','UINT32_MAX')]):
   body+='socket.state=(TcpState)Frama_C_unsigned_long_long_interval('+lo+','+hi+');e=tcpCheckSyn(&socket,&segment,length);/*@ assert inactive_'+str(k)+': e==ERROR_FAILURE; */\n'
  s=s[:first]+body+s[last:]
 entry.write_text(s);src=proof/'combined/command.json';a=json.load(src.open());a=[str(entry) if x==str(proof/'entry.c') else x.replace(str(proof/'eva'),str(d/'eva')).replace(str(proof/'combined'),str(d/'combined')) for x in a]
 if mode.endswith('target_only'):a[a.index('-wp-fct')+1]=fn
 extra={src,proof/'entry.c',entry,pathlib.Path(__file__),run/'why3.conf',run/'run-inputs.json',run/'core__net.c/config/net_config.h'}|set((proof/'view').glob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
 if (d/'combined/report.json').exists():
  g=json.load((d/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];rs=[x for x in csv.DictReader((d/'combined/properties.csv').open(),delimiter='\t') if x['function'] in [fn,'tcpSendResetSegment','tcpSendSegment','proofEvaGeneratedEntry']];v.write_json(d/'result.json',{'goals':g,'checks':rs});print(mode,sum(x['passed'] for x in g),len(g),collections.Counter(x['status'] for x in rs),flush=True)
  for x in g:
   if not x['passed']:print(x['goal'],flush=True)
 else:print(mode,status,flush=True)
