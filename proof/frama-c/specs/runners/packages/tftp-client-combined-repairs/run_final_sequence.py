"""Fixed combined-native and two-target final replay; no helper campaign replay."""
from pathlib import Path
import argparse,json,subprocess,sys,hashlib
p=argparse.ArgumentParser();p.add_argument('--open-run',type=Path,required=True);p.add_argument('--io-run',type=Path,required=True);p.add_argument('--combined',type=Path,required=True);p.add_argument('--native',type=Path,required=True);p.add_argument('--io-original-assets',type=Path,required=True);p.add_argument('--out',type=Path,required=True);z=p.parse_args();R=Path.cwd();P=Path(__file__).resolve().parent;Q=P.parent;C=z.combined.resolve();N=z.native.resolve();O=z.out.resolve();assert not O.exists();O.mkdir();bo=z.open_run.resolve();bi=z.io_run.resolve();records=[];plans=[]
def phase(name,B,A,script,args,extra=()):
 out=O/name;cmd=[sys.executable,'-B',str(P/'run_captured.py'),'--baseline',str(B),'--assets',str(A),'--out',str(out)]
 for x in[C,N,*extra]:cmd+=['--input-root',str(x)]
 cmd+=['--',sys.executable,'-B',str(script),*map(str,args),'--out',str(out)];plans.append({'name':name,'argv':cmd,'out':str(out)})
phase('open-native',bo,N/'open-assets',Q/'tftp-client-open/fix-v1/run_fix_native.py',['--run',bo,'--assets',N/'open-assets'])
phase('read-native',bi,z.io_original_assets.resolve(),Q/'tftp-client-io/run_counter_repair.py',['--run',bi,'--assets',z.io_original_assets.resolve(),'--repair',N/'io-repair'])
for slug,B,script in [('open',bo,'prepare_import.py'),('io',bi,'prepare_import_v4.py')]:phase(slug+'-import',B,C/(slug+'-assets'),Q/('tftp-client-'+slug)/script,['--run',B,'--assets',C/(slug+'-assets')])
for slug,B in [('open',bo),('io',bi)]:
 A=C/(slug+'-assets');I=O/(slug+'-import');E=O/(slug+'-eva')
 phase(slug+'-eva',B,A,P/f'run_{slug}_final.py',['--run',B,'--assets',A,'--imports',I,'--phase','final-eva'],[I])
 phase(slug+'-wp',B,A,P/f'run_{slug}_final.py',['--run',B,'--assets',A,'--imports',I,'--eva',E,'--phase','final-wp'],[I,E])
(O/'plan.json').write_text(json.dumps({'argv':[sys.executable,*sys.argv],'cwd':str(R),'plans':plans,'source_sha256':hashlib.sha256((C/'forward/tftp/tftp_client.c').read_bytes()).hexdigest(),'scope':'Two changed functions only, existing clauses and fixed budgets. Helper evidence stays qualified; native is finite.'},indent=2)+'\n')
for row in plans:
 with(O/(row['name']+'.stdout')).open('w')as f:rc=subprocess.run(row['argv'],cwd=R,stdout=f,stderr=subprocess.STDOUT).returncode
 records.append(dict(row,exit=rc));(O/'status.json').write_text(json.dumps(records,indent=2)+'\n');print(row['name'],rc,flush=True);assert rc==0,row['name']
