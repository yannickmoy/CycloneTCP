"""Read-only accounting of the stopped, untested second contract revision."""
from pathlib import Path
import argparse,hashlib,json
p=argparse.ArgumentParser();p.add_argument('--evidence',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();e=a.evidence.resolve();assert not a.out.exists();a.out.mkdir()
def h(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def load(path):return json.loads(path.read_text())
mapping=load(e/'FORMAL_MAP02.json');rows=load(e/'formal02/schedule.json');assert rows==mapping['planned_schedule'] and len(rows)==64
stages=sorted(path.parent for path in (e/'formal02').glob('*/command.json'));assert stages==[e/'formal02/parse']
stage=stages[0];assert load(stage/'command.json')==rows[0];status=load(stage/'status.json');assert status['kind']=='zero-goal' and status['returncode']==1 and status['timeout'] is False
assert not status['report_exists'] and not status['csv_exists'] and h(stage/'proof.log')==status['log_sha256']
argv=rows[0]['argv'];wrong=Path(argv[argv.index('-wp-why3-config')+1]);correct=e/'baseline01/run/why3.conf';assert not wrong.exists() and correct.is_file()
log=(stage/'proof.log').read_text();assert str(wrong) in log and 'does not exist' in log and 'invalid user input' in log
assert not (e/'formal02/statuses.json').exists() and not list((e/'formal02').glob('*/report.json'))
captures=[]
for name,want in [('preparation-full02',0),('formal-preparation-full02',0),('formal-full02',1),('rollforward-full01',1)]:
 directory=e/name;before=load(directory/'inputs-before.json');assert before==load(directory/'inputs-after.json') and load(directory/'freeze.json')['unchanged'] is True and load(directory/'status.json')['exit']==want
 captures.append({'path':str(directory),'count':len(before),'exit':want,'before_sha256':h(directory/'inputs-before.json'),'after_sha256':h(directory/'inputs-after.json')})
old=load(e/'preparation-audit02/consumption.json');new=load(e/'prepared02/consumption.json');assert old['source_inputs']==new['source_inputs']
result={'planned_stages':64,'executed_stages':1,'substantive_stages_executed':0,'actual_stage':rows[0],'status':status,'wrong_config':str(wrong),'wrong_config_exists':False,'existing_config':str(correct),'existing_config_sha256':h(correct),'log_sha256':h(stage/'proof.log'),'captures':captures,'original_c_h_inputs_equal':True,'scope':'Producer path error before any revised WP/Eva schedule. Earlier successful zero-goal revision2 preparation is not proof evidence. Retained formal01/native scopes stay bound to revision1. User prioritizes integration, so no corrected proof invocation is performed. No historical failure or seal is rewritten.','reviewed':False,'accepted':False,'certified':False}
(a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'planned':64,'executed_zero_goal':1,'substantive_executed':0}))
