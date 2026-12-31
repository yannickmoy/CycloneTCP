from pathlib import Path
import argparse,json,subprocess,os
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--contracts',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();rp=Path(__file__).resolve().parent.parent;steps=[('publication',['python3','-B',str(Path(__file__).with_name('publish_manifest.py')),'--evidence',str(e),'--contracts',str(a.contracts.resolve())]),('plans',['python3','-B',str(rp/'ipv6-extension-parsing-plans-continuous-v1/prepare_plan.py'),'--baseline',str(e/'baseline1/run'),'--out',str(e/'plans1')])];rows=[]
for name,cmd in steps:
 (e/('metadata-'+name+'-argv.json')).write_text(json.dumps(cmd,indent=2)+'\n')
 with (e/('metadata-'+name+'.log')).open('xb') as f:rc=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT).returncode
 rows.append({'name':name,'exit':rc});(e/'metadata-status.json').write_text(json.dumps(rows,indent=2)+'\n');os.sync();assert rc==0,(name,rc)
print('Metadata generation complete')
