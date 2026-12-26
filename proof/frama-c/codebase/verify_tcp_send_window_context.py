"""Caller diagnostics for TCP send-window updates, retaining flexible-array failures."""
import argparse,pathlib,json,sys,subprocess,csv,collections,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--global-header',action='store_true');p.add_argument('--modes',nargs='+',choices=['stale','persist','general','general_target_only'],default=['stale','persist','general_target_only']);args=p.parse_args();proof=args.proof_run.resolve();w=args.out.resolve();w.mkdir();run=args.run.resolve();profile=run/'core__net.c';fn='tcpUpdateSendWindow'
for mode in args.modes:
 d=w/mode;d.mkdir();(d/'eva').mkdir();(d/'combined').mkdir();entry=d/'entry.c'
 if mode=='stale':body=r'''Socket s;TcpHeader h;s.sndWndShift=(uint8_t)Frama_C_interval(0,31);h.window=(uint16_t)Frama_C_interval(0,UINT16_MAX);s.sndWl1=1;h.seqNum=0;tcpUpdateSendWindow(&s,&h);/*@ assert inactive: !\initialized(&s.sndWnd) && !\initialized(&s.sndWl2); */'''
 elif mode=='persist':body=r'''Socket s;TcpHeader h;s.sndWndShift=31;h.window=2;s.sndWl1=0;s.sndWl2=0;s.sndWnd=1;s.maxSndWnd=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);h.seqNum=1;h.ackNum=0;systemTicks=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);tcpUpdateSendWindow(&s,&h);/*@ assert persisted: s.sndWnd==0 && s.wndProbeCount==0 && s.persistTimer.running==TRUE; */'''
 else:body=(proof/'entry.c').read_text().split('void proofEvaGeneratedEntry(void) {',1)[1].rsplit('}',1)[0].split('/*@ assert deliberately_false:')[0]
 if args.global_header:body=body.replace('TcpHeader h;','')
 entry.write_text('#include "'+str(proof.resolve()/'view/tcp_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\n'+('TcpHeader h;\n' if args.global_header else '')+'void proofEvaGeneratedEntry(void) {\n'+body+'\n/*@ assert deliberately_false: \\false; */\n}\n')
 src=proof/'combined/command.json';a=json.load(src.open());a=[str(entry.resolve()) if x==str((proof/'entry.c').resolve()) else x for x in a];a=[x.replace(str((proof/'eva').resolve()),str((d/'eva').resolve())).replace(str((proof/'combined').resolve()),str((d/'combined').resolve())) for x in a]
 if mode=='general_target_only':a[a.index('-wp-fct')+1]=fn
 extra={pathlib.Path(__file__),entry,src,run/'why3.conf',run/'run-inputs.json',profile/'config/net_config.h'}|set((proof/'view').rglob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
 for stage in ['eva','combined']:
  f=d/stage/'properties.csv'
  if f.exists():
   rows=[x for x in csv.DictReader(f.open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(d/(stage+'-result.json'),rows);print(mode,stage,collections.Counter(x['status'] for x in rows),flush=True)
 if (d/'combined/report.json').exists():
  g=json.load((d/'combined/report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
