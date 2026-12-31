"""Extract the unchanged legacy per-unit profile without its inline-contract gate.

This prepares commands, not a proof baseline. Canonical importer consumption is a
separate required stage; failed old baseline attempts remain preserved.
"""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,shlex,subprocess,sys,types

def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,x):
    with p.open('x')as f:json.dump(x,f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
def main():
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
    root=a.root.resolve();out=a.out.resolve();assert not out.exists();out.mkdir(parents=True)
    code=root/'proof/frama-c/codebase';sys.path.insert(0,str(code));sys.path.insert(0,str(code.parent))
    spec=importlib.util.spec_from_file_location('profile_recipe',code/'verify_codebase.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);assert m.ROOT==root
    unit='ipv4/arp.c';overrides=m.entry_overrides(unit,(root/unit).read_text());assert overrides=={}
    folder=out/'ipv4__arp.c';config=folder/'config';config.mkdir(parents=True)
    (config/'net_config.h').write_text('#include "'+str(code/'config/net_config.h')+'"\n')
    flags=m.native_flags(unit,root.parent/'Common',config)
    version=subprocess.check_output(['gcc','-dumpversion'],text=True).strip().split('.')[0]
    args=types.SimpleNamespace(string_model='local-no-non-escaping');model=m.policy.model(args,os.environ)
    cpp=m.policy.cpp_arguments(shlex.join(['-D__GNUC__='+version,*flags,'-include',str(root.parent/'Common/error.h'),'-include','strings.h']),args)
    native=['gcc','-std=c11',*flags,'-fsyntax-only',unit]
    parse=['frama-c','-machdep','x86_64','-cpp-extra-args='+cpp,unit,'-print','-ocode',str(folder/'parsed.c')]
    (folder/'native-command.txt').write_text(shlex.join(native)+'\n');(folder/'parse-command.txt').write_text(shlex.join(parse)+'\n')
    commands=[]
    def run(name,argv):
        with(out/(name+'.log')).open('wb')as f:r=subprocess.run(argv,cwd=root,stdout=f,stderr=subprocess.STDOUT,timeout=45)
        commands.append({'name':name,'argv':argv,'cwd':str(root),'returncode':r.returncode});save(out/(name+'-command.json'),commands[-1]);assert r.returncode==0,name
    run('native',native)
    baseline=folder/'baseline-arp.c'
    if unit in m.verify.approved_baseline.FILES:baseline.write_text(m.verify.approved_baseline.expected_source(root,unit),errors='surrogateescape')
    else:baseline.write_bytes(subprocess.check_output(['git','show',m.verify.BASE+':'+unit],cwd=root))
    run('preprocess-baseline',['gcc','-std=c11',*flags,'-E','-P',str(baseline)])
    run('preprocess-current',['gcc','-std=c11',*flags,'-E','-P',unit])
    assert (out/'preprocess-baseline.log').read_bytes()==(out/'preprocess-current.log').read_bytes()
    why3=out/'why3.conf';why3.write_text('[main]\nmagic = 14\n');run('why3-detect',['why3','config','detect','-C',str(why3)])
    save(out/'result.json',{'source':str(root/unit),'source_sha256':h(root/unit),'configuration_sha256':h(config/'net_config.h'),'string_model':model,'commands':commands,'native_preprocessed_sha256':h(out/'preprocess-current.log'),'recipe_module':str(code/'verify_codebase.py'),'recipe_payload':str(m.__runner_source__),'recipe_payload_sha256':h(m.__runner_source__),'native_flags':flags,'parse_recipe_only':parse,'scope':'Same actual profile recipe and native executable baseline comparison. No source-integrity policy edited or shared check bypass presented as success. No bare-source Frama analysis executed; canonical imported readiness and baseline still required.','reviewed':False,'accepted':False,'certified':False})
    print(json.dumps({'profile':str(folder),'native_preprocess_equal':True,'analysis_performed':False}))
if __name__=='__main__':main()
