"""Check every original effective interface after context addition; source selection is explicit."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,re,shlex,sys
p=argparse.ArgumentParser();p.add_argument('--consumption',type=Path,required=True);p.add_argument('--printed',type=Path,required=True);p.add_argument('--baseline-command',type=Path,required=True);p.add_argument('--native-driver',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists()
def h(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
c=json.loads(a.consumption.read_text());root=Path(c['root']);tools=root/'proof/frama-c/specs/tools';sys.path.insert(0,str(tools));import import_contracts as m
sp=importlib.util.spec_from_file_location('bound_native_driver',a.native_driver);d=importlib.util.module_from_spec(sp);sp.loader.exec_module(d)
def contracts(path):
 r=m.extract(path.read_text());assert len({x['function']for x in r})==len(r)
 return {x['function']:re.sub(r'\s+',' ',x['body']).strip()for x in r}
initial=contracts(Path(c['view'])/'imported.c');current=contracts(a.printed);assert len(initial)==c['all_effective_interfaces'];assert all(n in current and v==current[n]for n,v in initial.items()),[(n,current.get(n),v)for n,v in initial.items()if current.get(n)!=v]
actual=[]
for n in c['sources']:
 source=Path(n)
 try:original=root.parent/source.relative_to(Path(c['cwd']).parent)
 except ValueError:original=source.resolve()
 assert original.is_file()and m.c_tokens(source.read_text())==m.c_tokens(original.read_text())
 actual.append({'view':str(source),'view_sha256':h(source),'original':str(original),'original_sha256':h(original)})
baseline=shlex.split(a.baseline_command.read_text());base_sources=[];noninput_c_arguments=[]
for index,arg in enumerate(baseline):
 if arg.endswith('.c') and index and baseline[index-1] in ['-ocode']:
  noninput_c_arguments.append({'argument':arg,'preceding_option':baseline[index-1],'role':'printed output, not a translation unit'});continue
 if arg.endswith('.c'):
  x=Path(arg);x=x if x.is_absolute()else root/x
  assert x.is_file(),x
  base_sources.append({'path':str(x),'sha256':h(x)})
formal={Path(x['original']).resolve()for x in actual};native={(root/x).resolve()for x in d.UNITS};omitted=[x for x in base_sources if Path(x['path']).resolve()not in formal]
result={'consumption_sha256':h(a.consumption),'printed':str(a.printed),'printed_sha256':h(a.printed),'initial_interfaces':len(initial),'all_initial_interfaces_match':True,'additional_context_interfaces':sorted(set(current)-set(initial)),'actual_formal_units':actual,'baseline_command':{'path':str(a.baseline_command),'sha256':h(a.baseline_command),'argv':baseline},'baseline_c_units':base_sources,'excluded_output_arguments':noninput_c_arguments,'omitted_baseline_c_units':omitted,'native_units':[{'path':str(x),'sha256':h(x)}for x in sorted(native)],'formal_only':[str(x)for x in sorted(formal-native)],'native_only':[str(x)for x in sorted(native-formal)],'qualification':'Generated/strategy omissions are enumerated from actual argv, not inferred from filenames or historical runs. Original bodies retain equal C tokens; all initial effective merged interfaces are checked after fixture addition. Additional fixtures have their own annotations/default clauses and are not project API closure. No accepted helper status is imported.','reviewed':False,'accepted':False,'certified':False};a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'effective_initial':len(initial),'extra_fixture':len(set(current)-set(initial)),'formal_units':len(formal),'native_units':len(native),'omitted':len(omitted)}))
