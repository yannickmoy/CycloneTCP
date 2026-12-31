"""Fresh default-print diagnostics over unchanged prepared structural logger views.

Preserve the complete full-print attempt. No helper/model/source clauses are
removed from analysis; only the serialized diagnostic representation changes.
"""
from pathlib import Path
import argparse, collections, hashlib, importlib.util, json, os, re, subprocess, sys

p=argparse.ArgumentParser()
for name in ['root','prepared','previous_capture','predecessor','baseline','out']:
    p.add_argument('--'+name.replace('_','-'),type=Path,required=True)
p.add_argument('--plan-only',action='store_true')
a=p.parse_args()
labels=['reference','bare','imported']; plans=[]
for label in labels:
    old=json.loads((a.prepared/(label+'-argv.json')).read_text())
    argv=old['argv'][:]
    assert argv.count('-print-libc')==1
    argv.remove('-print-libc')
    argv[argv.index('-ocode')+1]=str(a.out/(label+'.c'))
    argv[argv.index('-audit-prepare')+1]=str(a.out/(label+'-audit.json'))
    plans.append({'label':label,'argv':argv,'cwd':old['cwd'],'wall_seconds':90})
if a.plan_only:
    print(json.dumps(plans,indent=2));raise SystemExit
assert not a.out.exists();a.out.mkdir(parents=True)
def h(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def load(path):return json.loads(Path(path).read_text())
def save(path,data):
    with path.open('x') as stream:
        json.dump(data,stream,indent=2);stream.write('\n');stream.flush();os.fsync(stream.fileno())
assert load(a.previous_capture/'status.json')=={'exit':1}
assert load(a.previous_capture/'freeze.json')['unchanged']
assert load(a.previous_capture/'inputs-before.json')==load(a.previous_capture/'inputs-after.json')
assert "assert allrows['reference']==allrows['imported']" in (a.previous_capture/'command.log').read_text()
assert load(a.prepared/'generated-freeze.json')['unchanged']
generated=load(a.prepared/'generated-inputs-before.json')
assert generated==load(a.prepared/'generated-inputs-after.json')
for path,binding in generated.items():
    assert h(path)==binding['sha256'] and str(Path(path).resolve())==binding['resolved']
spec=importlib.util.spec_from_file_location('preserved_preparation',a.predecessor)
prior=importlib.util.module_from_spec(spec);spec.loader.exec_module(prior)
m=prior.load(a.root)
def contracts(text):
    return m.extract(text)
def table(rows):
    return {r['function']:re.sub(r'\s+',' ',r['body']).strip() for r in rows}
full_rows={label:contracts((a.prepared/(label+'.c')).read_text()) for label in labels}
full={label:table(rows) for label,rows in full_rows.items()}
assert all(load(a.prepared/(label+'-status.json'))=={'returncode':0,'timeout':False} for label in labels)
assert full['reference'].keys()<=full['imported'].keys()
assert all(value==full['imported'][name] for name,value in full['reference'].items())
full_difference={
    'counts':{label:{'rows':len(rows),'unique_names':len(full[label]),
                    'duplicate_extractor_names':{k:v for k,v in collections.Counter(r['function'] for r in rows).items() if v>1}}
              for label,rows in full_rows.items()},
    'extra_imported_names':sorted(full['imported'].keys()-full['reference'].keys()),
    'common_interfaces_equal':True,
    'scope':'Full libc printing plus importer keep-unused-symbols exposes additional declarations. The generic function extractor also sees repeated __attribute__ names among these additional declarations; those are not accepted as distinct function identities. This diagnostic is preserved, and no library clause is deleted or replaced in the actual frontend/model inputs.'}
save(a.out/'full-print-difference.json',full_difference)
save(a.out/'schedule.json',plans)
save(a.out/'generated-inputs-before.json',generated)
try:
    for row in plans:
        label=row['label'];save(a.out/(label+'-argv.json'),row)
        with (a.out/(label+'.log')).open('xb') as stream:
            try:
                result=subprocess.run(row['argv'],cwd=row['cwd'],stdout=stream,stderr=subprocess.STDOUT,timeout=row['wall_seconds'])
                status={'returncode':result.returncode,'timeout':False}
            except subprocess.TimeoutExpired:
                status={'returncode':None,'timeout':True}
        save(a.out/(label+'-status.json'),status)
        assert status=={'returncode':0,'timeout':False},label
    normalized={label:(a.out/(label+'.c')).read_text() for label in labels}
    rows={label:contracts(text) for label,text in normalized.items()}
    effective={label:table(value) for label,value in rows.items()}
    assert all(len(rows[label])==len(effective[label]) for label in labels),'Ambiguous default-print function identity'
    assert effective['reference']==effective['imported']
    assert effective['bare']=={k:v for k,v in effective['reference'].items() if k not in prior.TARGETS}
    bodies={}
    for label,text in normalized.items():
        bodies[label]={}
        for name in prior.TARGETS:
            found=list(re.finditer(r'^void\s+'+re.escape(name)+r'\s*\([^;{}]*\)\s*\{',text,re.M));assert len(found)==1
            start=found[0].end()-1;depth=0
            for token in m.TOKENS.finditer(text,start):
                if token[0]=='{':depth+=1
                elif token[0]=='}':
                    depth-=1
                    if depth==0:
                        bodies[label][name]=m.c_tokens(text[start:token.end()]);break
            else:raise AssertionError('Missing body end')
    assert bodies['reference']==bodies['bare']==bodies['imported']
    assert bodies['imported']==load(a.prepared/'profile-body-audit.json')['body_tokens']
    sources={};changes=[]
    for repo in ['CycloneTCP','Common','CycloneCRYPTO','CycloneSSL']:
        origin=a.root.parent/repo
        for directory,dirs,names in os.walk(origin):
            dirs[:]=[n for n in dirs if not n.startswith('out-') and n not in ('.git','.frama-c','__pycache__','fixes','specs')]
            for name in names:
                path=Path(directory)/name
                if path.suffix in ('.c','.h'):sources[str(Path(repo)/path.relative_to(origin))]=h(path)
    for name in ['ntp/ntp_debug.c','ntp/ntp_debug.h']:
        source=a.root/name;text=source.read_text();selected=[r for r in m.extract(text) if r['function'] in prior.TARGETS]
        assert len(selected)==len(prior.TARGETS)
        for variant in ['reference','candidate']:
            assert m.c_tokens(text)==m.c_tokens((a.prepared/variant/'CycloneTCP'/name).read_text())
        changes.append({'path':'CycloneTCP/'+name,'original_sha256':h(source),
                        'edits':[{'start':r['start'],'end':r['end'],'function':r['function'],'original_contract':text[r['start']:r['end']]} for r in selected]})
    share=Path(load(a.prepared/'share-path.json')['path']);deps={}
    for label,variant in [('reference','reference'),('bare','candidate'),('imported','candidate')]:
        paths=m.stable_dependencies(m.audit_sources(a.out/(label+'-audit.json'),a.prepared/variant/'CycloneTCP'))
        paths=[share/str(q)[len('/FRAMAC_SHARE/'):] if str(q).startswith('/FRAMAC_SHARE/') else q for q in paths]
        deps[label]={str(q):h(q) for q in paths}
    key=lambda label,variant:sorted(name.replace(str(a.prepared/variant),'PRIVATE') for name in deps[label])
    assert key('reference','reference')==key('bare','candidate')==key('imported','candidate')
    command=plans[2]['argv'];frontend=command[1:command.index('-acsl-import-keep-unused-symbols')]
    units=[str(a.prepared/'candidate/CycloneTCP'/u) for u in prior.UNITS]
    result={'root':str(a.root),'view':str(a.prepared),'normalization':str(a.out),
            'original':str(a.prepared/'reference/CycloneTCP'),'cwd':str(a.prepared/'candidate/CycloneTCP'),
            'frontend':frontend,'sources':units,'sidecar':str(a.prepared/'contracts.acsl'),
            'sidecar_sha256':h(a.prepared/'contracts.acsl'),'candidate_functions':prior.TARGETS,
            'matched_effective_contracts':{name:effective['imported'][name] for name in prior.TARGETS},
            'comparison_effective_contracts':effective['reference'],'all_effective_interfaces':len(effective['reference']),
            'unchanged_interfaces_equal':True,'source_inputs':sources,'changes':changes,'dependencies':deps,
            'full_print_diagnostic':{'path':str(a.out/'full-print-difference.json'),'sha256':h(a.out/'full-print-difference.json')},
            'scope':'Exact default-print project/used-interface comparison and target executable-body identity. Full-print additional retained library declarations remain separately diagnosed; installed library/model bytes and actual frontend origins are unchanged. No general equivalence certificate for unused library declarations or helper acceptance.',
            'reviewed':False,'accepted':False,'certified':False}
    save(a.out/'body-audit.json',bodies);save(a.out/'consumption.json',result)
finally:
    after={path:{'resolved':str(Path(path).resolve()),'sha256':h(path)} for path in generated}
    save(a.out/'generated-inputs-after.json',after)
    save(a.out/'generated-freeze.json',{'unchanged':generated==after,'count':len(generated)})
    assert generated==after
print(json.dumps({'zero_goal_commands':3,'effective_interfaces':len(effective['reference']),'no_helper_clause_changes':True}))
