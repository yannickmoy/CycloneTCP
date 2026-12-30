import argparse,pathlib,json,hashlib,os
p=argparse.ArgumentParser();p.add_argument('--capture',type=pathlib.Path,required=True);p.add_argument('--prior-census',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);a=p.parse_args();a.out.mkdir();inputs=json.loads((a.capture/'inputs-before.json').read_text());scope=json.loads((a.capture/'capture-scope.json').read_text());prior=json.loads(a.prior_census.read_text());required=set()
for row in prior['tools']:required.add(row['argv'][1]);required.update(row['resolved_dependencies'])
for path in required:assert path in inputs and hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()==inputs[path],path
for row in scope['compiler_discovery']:
 if row['resolved']:assert row['resolved'] in inputs
assert scope['complete_runtime_roots_all_files'] and scope['python_stdlib_root'] and scope['compiler_toolchain_root']
(a.out/'result.json').write_text(json.dumps({'exit':0,'prior_tool_census_files_now_captured':sorted(required),'input_count':len(inputs),'elf_commands':len(scope['elf_discovery']),'share_roots':scope['share_roots'],'runtime_roots':scope['complete_runtime_roots'],'no_historical_coverage_claim':True},indent=2)+'\n');os.sync();print('Toolchain/runtime capture preflight passed')
