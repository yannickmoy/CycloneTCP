from pathlib import Path
import argparse,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--setup',type=Path,required=True);p.add_argument('--plans',type=Path,required=True);p.add_argument('--capture',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--phase',required=True);a=p.parse_args();a.out.mkdir();rp=Path(__file__).resolve().parent.parent;plan=json.loads((a.plans/'schedule.json').read_text());stages=[]
for row in plan['phases'][a.phase]:
 out=a.out/row['name'];cmd=['python3','-B',str(rp/'original-body-reuse-continuous-v5/replay.py'),'--setup',str(a.setup.resolve()/'parse'),'--analysis',str((a.plans/row['analysis']).resolve()),'--capture',str(a.capture.resolve()),'--out',str(out.resolve())]
 (a.out/(row['name']+'-wrapper-argv.json')).write_text(json.dumps(cmd,indent=2)+'\n')
 with (a.out/(row['name']+'-wrapper.log')).open('xb') as f:rc=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT).returncode
 stages.append({'name':row['name'],'wrapper_exit':rc,'argv':cmd,'analysis':json.loads((out/'analysis.status.json').read_text()) if (out/'analysis.status.json').exists() else None,'report_exists':(out/'report.json').exists(),'eva_csv_exists':(out/'eva-properties.csv').exists()});(a.out/'stages.json').write_text(json.dumps(stages,indent=2)+'\n');os.sync();print(row['name'],rc,flush=True)
 assert rc==0,'Reuse/source/command guard failed; no automatic retry'
