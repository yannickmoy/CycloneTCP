"""Continue only the failed additive candidate parse after canonical import closed."""
from pathlib import Path
import argparse,difflib,hashlib,importlib.util,json,os,re,subprocess,sys
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text())
def save(p,x):
    with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def main():
    p=argparse.ArgumentParser()
    for n in ['root','prior','template','contexts','out']:p.add_argument('--'+n,type=Path,required=True)
    a=p.parse_args();root=a.root.resolve();old=a.prior.resolve();out=a.out.resolve();assert not out.exists();out.mkdir(parents=True)
    tools=root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked_importer',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    canonical=load(old/'canonical/run.json');assert canonical['mode']=='catalog-checked-integrated' and 'original-C' in canonical['source_mode']
    for prefix in ['inputs','analysis-inputs']:
        assert load(old/'canonical'/f'{prefix}-before.json')==load(old/'canonical'/f'{prefix}-after.json')
    source_sha=canonical['sources'];assert all(h(f)==d for f,d in source_sha.items())
    imported=old/'canonical/resolved/project.acsl';raw=imported.read_text();clock=load(old/'clock-resolution.json')
    assert h(clock['source'])==clock['source_sha256'] and h(clock['template'])==clock['template_sha256']
    cache=load(old/'profile.json')['cache_size'];candidate=a.template.read_text().replace('@CACHE_SIZE@',str(cache))
    body=re.search(r'^function arpResolve:\n  contract:\n(.*)',candidate,re.M|re.S).group(1)
    body='\n'.join(x for x in body.splitlines()if not x.strip().startswith('//'))+'\n'
    requirements,guarantees=body.split('    ensures ',1);guarantees='    ensures '+guarantees
    assert len(re.findall(r'    requires .*?;\n',requirements,re.S))==6
    item=re.search(r'^function arpResolve:\n  contract:\n(.*?)(?=^function |\Z)',raw,re.M|re.S);assert item
    assert 'requires' not in item.group(1)
    positive=raw[:item.start(1)]+requirements+item.group(1)+guarantees+raw[item.end(1):]
    positive+='\nfunction osGetSystemTime:\n  contract:\n'+clock['raw'][3:-2]+'\n'
    (out/'candidate.acsl').write_text(positive)
    failed=(old/'candidate.acsl').read_text()
    # Exact clause multiset is unchanged: only requires move before exits.
    strip=lambda s:re.sub(r'\s+',' ',s).strip()
    old_target=re.search(r'^function arpResolve:\n  contract:\n(.*?)(?=^function |\Z)',failed,re.M|re.S).group(1)
    new_target=re.search(r'^function arpResolve:\n  contract:\n(.*?)(?=^function |\Z)',positive,re.M|re.S).group(1)
    assert strip(old_target.replace(requirements,''))==strip(new_target.replace(requirements,''))
    assert failed.count(requirements)==positive.count(requirements)==1
    # All other function interfaces stay byte-identical.
    old_without=re.sub(r'^function arpResolve:\n  contract:\n.*?(?=^function |\Z)','',failed,flags=re.M|re.S)
    new_without=re.sub(r'^function arpResolve:\n  contract:\n.*?(?=^function |\Z)','',positive,flags=re.M|re.S)
    assert strip(old_without)==strip(new_without)
    save(out/'ordering-correction.json',{'prior':str(old/'candidate.acsl'),'prior_sha256':h(old/'candidate.acsl'),'current_sha256':h(out/'candidate.acsl'),'exact_diff':''.join(difflib.unified_diff(failed.splitlines(True),positive.splitlines(True))),'scope':'Same six requirements, original terminates/exits, all guarantees/behaviors and clock clauses. Requirements move before original exits to satisfy ACSL ordering. No semantic domain/refinement or helper clause change.'})
    actual=canonical['analysis'];base=list(actual[:actual.index('-then')])
    for flag in ['-cache','-state','-audit-prepare']:
        if flag in base:
            i=base.index(flag);del base[i:i+2]
    i=base.index('-acsl-import');assert Path(base[i+1])==imported;original=list(base);base[i+1]=str(out/'candidate.acsl')
    cwd=old/'canonical/source-view/CycloneTCP';argv=[*base,str(a.contexts),'-then','-print','-no-unicode','-audit-prepare',str(out/'candidate-audit.json'),'-ocode',str(out/'candidate-effective.c')]
    save(out/'candidate-parse-argv.json',{'argv':argv,'cwd':str(cwd),'wall_seconds':90})
    with(out/'candidate-parse.log').open('xb')as f:
        try:r=subprocess.run(argv,cwd=cwd,stdout=f,stderr=subprocess.STDOUT,timeout=90);status={'returncode':r.returncode,'timeout':False}
        except subprocess.TimeoutExpired:status={'returncode':None,'timeout':True}
    save(out/'candidate-parse-status.json',status);assert status=={'returncode':0,'timeout':False}
    originalrows={s['function']:re.sub(r'\s+',' ',s['body']).strip()for s in m.extract((old/'canonical/effective.c').read_text())}
    rows={s['function']:re.sub(r'\s+',' ',s['body']).strip()for s in m.extract((out/'candidate-effective.c').read_text())}
    assert {k:v for k,v in rows.items()if k in originalrows and k not in ['arpResolve','osGetSystemTime']}=={k:v for k,v in originalrows.items()if k not in ['arpResolve','osGetSystemTime']}
    assert all(n in rows['arpResolve']for n in ['result_set','pending_result','disabled_result','cached_result'])
    variants={};matches=list(re.finditer(r'    requires .*?;\n',body,re.S));assert len(matches)==6
    for name,index in [('missing_state',1),('missing_ip',2),('missing_output',4)]:
        clause=matches[index].group();assert positive.count(clause)==1;text=positive.replace(clause,'\n'*clause.count('\n'),1);path=out/(name+'.acsl');path.write_text(text);variants[name]={'path':str(path),'sha256':h(path),'removed_clause':clause}
    path=out/'false_post.acsl';path.write_text(positive.replace('    ensures result_set:','    ensures negative_post: \\false;\n    ensures result_set:',1));variants['false_post']={'path':str(path),'sha256':h(path)}
    save(out/'variants.json',{'positive_sha256':h(out/'candidate.acsl'),'variants':variants})
    generated={str(q):h(q)for d in [old/'canonical/source-view',old/'canonical/resolved']for q in d.rglob('*')if q.is_file()};generated.update({str(q):h(q)for q in out.glob('*.acsl')});generated[str(a.contexts)]=h(a.contexts)
    save(out/'analysis-inputs.json',generated)
    save(out/'consumption.json',{'root':str(root),'cwd':str(cwd),'original_argv':original,'candidate_argv':base,'canonical_interface':str(imported),'candidate_interface':str(out/'candidate.acsl'),'original_effective':originalrows,'candidate_effective':rows,'source_units':list(source_sha),'source_sha256':source_sha,'catalog_sha256':h(root/'proof/frama-c/specs/contracts/catalog.json'),'generated_inputs':str(out/'analysis-inputs.json'),'actual_canonical_run':canonical,'scope':'Checked original-body canonical import reused unchanged from closed preparation03; fresh candidate-only ordering correction/consumption. Full ordinary-caller canonical setup blocked in prior7-unit attempt; this6-unit direct-helper closure is separate.'})
    save(out/'reused.json',{'canonical_run':str(old/'canonical/run.json'),'canonical_run_sha256':h(old/'canonical/run.json'),'original_effective_sha256':h(old/'canonical/effective.c'),'contexts':str(a.contexts),'contexts_sha256':h(a.contexts),'native_profile_headers':str(old/'native-headers-before.json'),'native_profile_headers_sha256':h(old/'native-headers-before.json'),'scope':'Completed canonical stages not repeated. Prior failed candidate parse preserved. Actual native header files are captured by the full outer before/after inventories; old preparation exception lacked its dedicated after subset.'})
    print(json.dumps({'interfaces':len(rows),'fresh_frama_commands':1,'reused_canonical':True,'substantive':False}))
if __name__=='__main__':main()
