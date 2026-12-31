"""Resolve current canonical sidecars against original ARP bodies, then check an additive candidate."""
from pathlib import Path
import argparse, difflib, hashlib, importlib.util, json, os, re, shlex, subprocess, sys

HERE = Path(__file__).resolve().parent
UNITS = ['ipv4/arp.c', 'ipv4/arp_cache.c', 'core/net_mem.c', 'core/nic.c', 'ipv4/ipv4_misc.c', 'ipv4/ipv4.c', '../Common/os_port_none.c']
TARGET = 'arpResolve'

def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p): return json.loads(Path(p).read_text())
def save(p, value):
    with p.open('x') as f:
        json.dump(value, f, indent=2); f.write('\n'); f.flush(); os.fsync(f.fileno())

def command(out, name, argv, cwd, timeout=90):
    save(out/(name+'-argv.json'), {'argv':argv, 'cwd':str(cwd), 'wall_seconds':timeout})
    with (out/(name+'.log')).open('xb') as f:
        try:
            r=subprocess.run(argv,cwd=cwd,stdout=f,stderr=subprocess.STDOUT,timeout=timeout)
            status={'returncode':r.returncode,'timeout':False}
        except subprocess.TimeoutExpired:
            status={'returncode':None,'timeout':True}
    save(out/(name+'-status.json'),status)
    assert status=={'returncode':0,'timeout':False}, (name,status)

def main():
    p=argparse.ArgumentParser()
    for n in ['root','legacy','baseline','template','runtime_before','out']:
        p.add_argument('--'+n.replace('_','-'),type=Path,required=True)
    a=p.parse_args(); root=a.root.resolve(); legacy=a.legacy.resolve(); out=a.out.resolve()
    assert not out.exists() and 'specs' not in out.parts; out.mkdir(parents=True)
    tools=root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools))
    spec=importlib.util.spec_from_file_location('checked_importer',tools/'import_contracts.py')
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    base=a.baseline/'ipv4__arp.c'
    old=shlex.split((base/'parse-command.txt').read_text())
    front=[x.replace(str(legacy.parent),str(root.parent)) for x in old[1:old.index('ipv4/arp.c')]]
    native=shlex.split((base/'native-command.txt').read_text())
    nativeflags=[x.replace(str(legacy.parent),str(root.parent)) for x in native[1:native.index('-fsyntax-only')]]
    before={str(Path(k).resolve()):v for k,v in load(a.runtime_before).items()}
    header_deps={}
    for name,args in [('headers',['-M','-MT','profile']),('macros',['-E','-dM']),('strict',['-Wall','-Wextra','-Werror','-fsyntax-only'])]:
        command(out,name,['gcc',*nativeflags,*args,str(HERE/'profile-check.c')],root)
        if name=='headers':
            paths=shlex.split((out/'headers.log').read_text().replace('\\\n',' ').split(':',1)[1])
            for value in paths:
                q=Path(value);q=(q if q.is_absolute() else root/q).resolve()
                assert before.get(str(q))==h(q),('Uncaptured header',q)
                header_deps[str(q)]=h(q)
    save(out/'native-headers-before.json',header_deps)
    macros=dict(re.findall(r'^#define ([A-Za-z_]\w*) ([^\n]+)$',(out/'macros.log').read_text(),re.M))
    cache=macros['ARP_CACHE_SIZE'];assert re.fullmatch('[1-9][0-9]*',cache)
    names=set(re.findall(r'^#define (\w+)(?:\s|$)',(out/'macros.log').read_text(),re.M))
    assert 'USE_NO_RTOS' in names and not names&{'__linux__','__FreeBSD__','_WIN32','ARP_CHANGE_STATE_HOOK'}
    save(out/'profile.json',{'cache_size':int(cache),'macros':macros,'configuration_sha256':h(base/'config/net_config.h'),'scope':'Measured profile unchanged; no disabled branch or altered configuration.'})

    # The canonical pipeline itself owns reconstruction, stripping, source binding,
    # original-name projection and unchanged installed libc/model origins.
    sources=[str((root/u).absolute()) for u in UNITS]
    argv=[sys.executable,'-B',str(tools/'import_contracts.py'),'run','--out',str(out/'canonical')]
    for source in sources:argv+=['--source',source]
    for flag in front:argv+=['--frontend-arg='+flag]
    argv+=['--','-print','-no-unicode','-ocode',str(out/'canonical/effective.c')]
    # This is zero-goal preparation. The shared importer records its individual
    # 180-second preparation limits; substantive schedules separately use90s.
    save(out/'canonical-command.json',{'argv':argv,'cwd':str(root),'kind':'zero-goal-importer-preparation'})
    with (out/'canonical.log').open('xb') as f:
        result=subprocess.run(argv,cwd=root,stdout=f,stderr=subprocess.STDOUT)
    save(out/'canonical-status.json',{'returncode':result.returncode})
    assert result.returncode==0
    canonical=load(out/'canonical/run.json');assert canonical['mode']=='catalog-checked-integrated'
    assert 'original-C' in canonical['source_mode']
    imported=out/'canonical/resolved/project.acsl'; raw=imported.read_text()
    cat=root/'proof/frama-c/specs/contracts/catalog.json';catalog=load(cat)
    entry=next(e for e in catalog['entries'] if e['repository']=='CycloneTCP' and e['source']=='proof/frama-c/models/snmp_boot_clock.h')
    source=root/entry['source'];template=cat.parent/entry['template']
    reconstructed=m.annotated_source(entry,source.read_text(),template.read_text())
    site=next(x for x in m.extract(reconstructed) if x['function']=='osGetSystemTime')
    assert hashlib.sha256(site['raw'].encode()).hexdigest()==next(x for x in entry['contracts'] if x['function']=='osGetSystemTime')['raw_sha256']
    conversion=re.findall(r'^#define OS_SYSTICKS_TO_MS\((\w+)\) (.+)$',(out/'macros.log').read_text(),re.M)
    assert len(conversion)==1 and re.sub(r'\s+','',conversion[0][1])=='('+conversion[0][0]+')'
    save(out/'clock-resolution.json',{'source':str(source),'source_sha256':h(source),'template':str(template),'template_sha256':h(template),'raw':site['raw'],'scope':'Existing canonical clock specification against actual noRTOS body, not inherited proof or replacement provider.'})
    candidate=a.template.read_text().replace('@CACHE_SIZE@',cache)
    assert '@' not in candidate and not re.search(r'^\s*#',candidate,re.M)
    candidate_body=re.search(r'^function arpResolve:\n  contract:\n(.*)',candidate,re.M|re.S).group(1)
    candidate_body='\n'.join(x for x in candidate_body.splitlines() if not x.strip().startswith('//'))+'\n'
    sections=list(re.finditer(r'^function (\w+):\n  contract:\n(.*?)(?=^function |\Z)',raw,re.M|re.S))
    target=[s for s in sections if s.group(1)==TARGET];assert len(target)==1
    assert not any(s.group(1)=='osGetSystemTime' for s in sections)
    item=target[0];positive=raw[:item.end()]+candidate_body+raw[item.end():]
    positive+='\nfunction osGetSystemTime:\n  contract:\n'+site['body']+'\n'
    (out/'candidate.acsl').write_text(positive)
    (out/'candidate-target.acsl').write_text('function arpResolve:\n  contract:\n'+candidate_body)
    save(out/'candidate-delta.json',{'canonical_sha256':h(imported),'candidate_sha256':h(out/'candidate.acsl'),'exact_diff':''.join(difflib.unified_diff(raw.splitlines(True),positive.splitlines(True))),'target_template':str(a.template),'template_sha256':h(a.template),'changed_interfaces':[TARGET,'osGetSystemTime'],'scope':'Additive candidate target guards/results/selected frames; exact canonical clock clauses only. No helper contract dropped or strengthened.'})

    actual=canonical['analysis'];cut=actual.index('-then');baseargv=actual[:cut]
    # Drop private output cache/state settings; each future analysis owns these.
    for flag in ['-cache','-state','-audit-prepare']:
        if flag in baseargv:
            i=baseargv.index(flag);del baseargv[i:i+2]
    i=baseargv.index('-acsl-import');assert Path(baseargv[i+1])==imported
    cwd=out/'canonical/source-view/CycloneTCP'
    original=list(baseargv);baseargv[i+1]=str(out/'candidate.acsl')
    command(out,'candidate-parse',[*baseargv,str(HERE/'contexts.c'),'-then','-print','-no-unicode','-audit-prepare',str(out/'candidate-audit.json'),'-ocode',str(out/'candidate-effective.c')],cwd)
    originalrows={s['function']:re.sub(r'\s+',' ',s['body']).strip() for s in m.extract((out/'canonical/effective.c').read_text())}
    rows={s['function']:re.sub(r'\s+',' ',s['body']).strip() for s in m.extract((out/'candidate-effective.c').read_text())}
    assert {k:v for k,v in rows.items() if k in originalrows and k not in [TARGET,'osGetSystemTime']}=={k:v for k,v in originalrows.items() if k not in [TARGET,'osGetSystemTime']}
    assert 'result_set' in rows[TARGET] and 'pending_result' in rows[TARGET] and 'disabled_result' in rows[TARGET] and 'cached_result' in rows[TARGET]
    variants={}
    for name,removed in [('missing_state',1),('missing_ip',2),('missing_output',4)]:
        matches=list(re.finditer(r'    requires .*?;\n',candidate_body,re.S));assert len(matches)==6
        rem=matches[removed];clause=rem.group(); assert positive.count(clause)==1
        text=positive.replace(clause,'\n'*clause.count('\n'),1);path=out/(name+'.acsl');path.write_text(text)
        variants[name]={'path':str(path),'sha256':h(path),'removed_clause':clause}
    false=positive.replace('    ensures result_set:', '    ensures negative_post: \\false;\n    ensures result_set:',1)
    path=out/'false_post.acsl';path.write_text(false);variants['false_post']={'path':str(path),'sha256':h(path)}
    save(out/'variants.json',{'positive_sha256':h(out/'candidate.acsl'),'variants':variants})
    generated={str(q):h(q)for d in [out/'canonical/source-view',out/'canonical/resolved']for q in d.rglob('*')if q.is_file()}
    generated.update({str(q):h(q)for q in out.glob('*.acsl')})
    save(out/'analysis-inputs.json',generated)
    save(out/'consumption.json',{'root':str(root),'cwd':str(cwd),'original_argv':original,'candidate_argv':baseargv,'canonical_interface':str(imported),'candidate_interface':str(out/'candidate.acsl'),'original_effective':originalrows,'candidate_effective':rows,'source_units':sources,'source_sha256':{s:h(s)for s in sources},'catalog_sha256':h(cat),'generated_inputs':str(out/'analysis-inputs.json'),'actual_canonical_run':canonical,'scope':'Checked original-body canonical import followed by additive candidate; other effective interfaces exact. Full target/callee/ordinary-caller closure is not established by parsing.'})
    after={q:h(q)for q in header_deps};assert header_deps==after;save(out/'native-headers-after.json',after)
    print(json.dumps({'interfaces':len(rows),'candidate_functions':[TARGET,'osGetSystemTime'],'substantive':False}))

if __name__=='__main__':main()
