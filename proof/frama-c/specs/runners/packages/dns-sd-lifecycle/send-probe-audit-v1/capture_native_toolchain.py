"""Read-only compiler/subprocess/startfile and ELF dependency discovery."""
from pathlib import Path
import argparse,hashlib,json,re,shutil,subprocess
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();a.out.mkdir(parents=True)
commands=[];files=set();programs=[]
for option in ['-print-prog-name='+x for x in ['cc1','collect2','as','ld']]+['-print-file-name='+x for x in ['libasan.so','libubsan.so','libgcc_s.so.1','libstdc++.so','libc.so','libc.so.6','libc_nonshared.a','crt1.o','Scrt1.o','crti.o','crtn.o','crtbegin.o','crtend.o','crtbeginS.o','crtendS.o']]:
 argv=['gcc',option];r=subprocess.run(argv,capture_output=True,text=True);assert r.returncode==0;value=r.stdout.strip();q=Path(value) if Path(value).is_absolute() else Path(shutil.which(value) or value);q=q.resolve();assert q.is_file();files.add(q);commands.append({'argv':argv,'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr,'resolved':str(q)})
 if '-print-prog-name' in option or ('.so' in q.name and q.read_bytes()[:4]==b'\x7fELF'):programs.append(q)
gcc=Path(shutil.which('gcc')).resolve();programs.append(gcc);files.add(gcc)
for q in programs:
 argv=['ldd',str(q)];r=subprocess.run(argv,capture_output=True,text=True);assert r.returncode==0 and 'not found' not in r.stdout;found=[]
 for name in re.findall(r'(?:=>[ \t]+|^[ \t]*)(/[^ \t\n]+)',r.stdout,re.M):
  dependency=Path(name).resolve();assert dependency.is_file();files.add(dependency);found.append(str(dependency))
 commands.append({'argv':argv,'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr,'resolved_files':found})
files.add(Path(shutil.which('ldd')).resolve());root=gcc.parent.parent;assert root.is_dir();result={'commands':commands,'compiler_root':str(root),'whole_compiler_root_will_be_captured':True,'selected_external_files':{str(q):hashlib.sha256(q.read_bytes()).hexdigest() for q in sorted(files)},'scope':'Prospective explicit selected toolchain/ELF bindings plus complete GCC installation root. Native01 did not capture all these files; no retrospective coverage inferred.'};(a.out/'result.json').write_text(json.dumps(result,indent=2)+'\n')
