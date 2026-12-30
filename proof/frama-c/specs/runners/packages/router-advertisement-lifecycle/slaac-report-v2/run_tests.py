"""Fixed policy and feature checks; logs outside frozen source assets."""
import argparse,pathlib,json,subprocess,sys
p=argparse.ArgumentParser();p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();out=a.out.resolve();out.mkdir()
plan=[{'name':'policy','argv':['python3','-m','unittest','discover','-s','proof/frama-c','-p','test_proof_policy.py']},{'name':'feature','argv':['python3','-m','unittest','discover','-s','proof/frama-c/codebase','-p','test_features.py']}]
plan.append({'name':'simple-alias','argv':['python3',str(pathlib.Path(__file__).resolve().parent.parent/'original-body-adapter-v5/test_simple_alias.py')]})
plan.append({'name':'projection-regression','argv':['python3',str(pathlib.Path(__file__).with_name('test_original_spelling.py'))]})
(out/'tests-plan.json').write_text(json.dumps(plan,indent=2)+'\n');status=[]
for row in plan:
 with (out/(row['name']+'-tests.log')).open('w') as stream:rc=subprocess.run(row['argv'],stdout=stream,stderr=subprocess.STDOUT,timeout=100).returncode
 status.append(row|{'exit':rc});print(row['name'],rc,flush=True)
(out/'tests-status.json').write_text(json.dumps(status,indent=2)+'\n');sys.exit(0 if all(x['exit']==0 for x in status) else 1)
