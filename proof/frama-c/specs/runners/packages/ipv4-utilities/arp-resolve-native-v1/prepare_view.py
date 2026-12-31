"""Create a native-only original-body candidate view from checked importer inputs."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,sys
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def load(p):return json.loads(Path(p).read_text())
def main():
    p=argparse.ArgumentParser();p.add_argument('--consumption',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();c=load(a.consumption);root=Path(c['root']);out=a.out.resolve();assert not out.exists();out.mkdir(parents=True)
    tools=root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));spec=importlib.util.spec_from_file_location('checked_importer',tools/'import_contracts.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    generated=load(c['generated_inputs']);assert all(h(f)==d for f,d in generated.items())
    canonical=Path(c['cwd']).parent;bindings={}
    for repo in ['CycloneTCP','Common','CycloneCRYPTO','CycloneSSL']:
        for directory,dirs,names in os.walk(root.parent/repo):
            dirs[:]=[d for d in dirs if d not in ['.git','.frama-c','specs','fixes','__pycache__']and not d.startswith('out-')]
            for name in names:
                original=Path(directory)/name
                if original.suffix not in ['.c','.h']:continue
                rel=original.relative_to(root.parent);staged=canonical/rel;selected=staged if staged.is_file()else original
                assert m.c_tokens(original.read_text())==m.c_tokens(selected.read_text()),str(rel)
                q=out/'project'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.symlink_to(selected)
                bindings[str(rel)]={'original':str(original),'original_sha256':h(original),'candidate':str(q),'candidate_resolved':str(selected.resolve()),'candidate_sha256':h(selected),'original_lines':original.read_text().count('\n'),'candidate_lines':selected.read_text().count('\n')}
    with(out/'result.json').open('x')as f:
        json.dump({'consumption':str(a.consumption),'consumption_sha256':h(a.consumption),'original_root':str(root),'candidate_root':str(out/'project/CycloneTCP'),'bindings':bindings,'scope':'Native-only view copies no executable changes. Canonical source/body binding plus exact C-token equality; actual compiler preprocessor comparison remains required. External candidate clauses are not runtime-instrumented by native compilation. No edits to canonical frozen inputs.'},f,indent=2);f.write('\n');f.flush();os.fsync(f.fileno())
    print(json.dumps({'bindings':len(bindings),'candidate_root':str(out/'project/CycloneTCP')}))
if __name__=='__main__':main()
