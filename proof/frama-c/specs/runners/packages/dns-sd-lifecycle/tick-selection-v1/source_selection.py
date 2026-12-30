"""Exact baseline versus substantive source selections, without equivalence inference."""
from pathlib import Path
import argparse,ast,hashlib,json,re,shlex,sys
p=argparse.ArgumentParser();p.add_argument('--baseline-command',type=Path,required=True);p.add_argument('--consumption',type=Path,required=True);p.add_argument('--native-driver',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();assert not a.out.exists();c=json.loads(a.consumption.read_text());root=Path(c['root']);sys.path.insert(0,str(root/'proof/frama-c/specs/tools'));import import_contracts as m
h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
argv=shlex.split(a.baseline_command.read_text());baseline=[]
for arg in argv:
 if arg.endswith('.c')and not arg.startswith('-'):
  path=Path(arg);path=path if path.is_absolute()else root/path;assert path.is_file();baseline.append({'argument':arg,'path':str(path),'sha256':h(path)})
assert len(baseline)==5;assert baseline[0]['argument']=='dns_sd/dns_sd_responder.c'
actual=[]
for n in c['sources']:
 path=Path(n)
 try:original=root.parent/path.relative_to(Path(c['cwd']).parent)
 except ValueError:original=path.resolve()
 assert original.is_file()and m.c_tokens(path.read_text())==m.c_tokens(original.read_text())
 actual.append({'view':str(path),'view_sha256':h(path),'original':str(original),'original_sha256':h(original),'executable_tokens_equal':True})
kept={x['original']for x in actual};omitted=[x for x in baseline if x['path']not in kept];assert len(omitted)==4
printed=Path(c['view'])/'imported.c';effective={r['function']:re.sub(r'\s+',' ',r['body']).strip()for r in m.extract(printed.read_text())};interfaces=[]
for row in omitted:
 path=Path(row['path']);row['kind']='generated contract declarations'if path.name=='callee-contracts.c'else'proof strategy unit';row['source_text_sha256']=h(path)
 if path.name=='callee-contracts.c':
  for item in m.extract(path.read_text()):
   body=path.read_text()[item['start']:item['end']];interfaces.append({'function':item['function'],'generated_source':str(path),'generated_block':body,'generated_block_sha256':hashlib.sha256(body.encode()).hexdigest(),'actual_effective_present':item['function']in effective,'actual_effective_contract':effective.get(item['function']),'comparison':'No baseline/current equivalence asserted. Current actual-body source/header interfaces are consumed and independently qualified; generated declarations are not a proved provider.'})
units=None
for node in ast.parse(a.native_driver.read_text()).body:
 if isinstance(node,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='UNITS'for t in node.targets):units=ast.literal_eval(node.value)
assert units and len(units)==20;native=[(root/u).resolve()for u in units];formal={Path(x['original']).resolve()for x in actual};extra=sorted(str(x)for x in formal-set(native));assert extra==sorted(str(root/x)for x in ['core/socket.c','mdns/mdns_responder.c','mdns/mdns_responder_misc.c'])
result={'baseline_command':str(a.baseline_command),'baseline_command_sha256':h(a.baseline_command),'baseline_source_arguments':baseline,'actual_formal_units':actual,'omitted_baseline_units':omitted,'omitted_generated_contracts':interfaces,'imported_print':str(printed),'imported_print_sha256':h(printed),'native_driver':str(a.native_driver),'native_driver_sha256':h(a.native_driver),'actual_native_units':[{'path':str(x),'sha256':h(x)}for x in native],'formal_only_units':extra,'portfolio_change':'Baseline custom TIP/DnsParseSMT and three strategy units are not loaded; current schedule uses recorded Qed/Alt-Ergo/Z3/CVC5 Typed modular portfolio with the same1s prover bound. No claim of identical baseline obligations or strategy equivalence.','scope':'23 actual formal units versus20 actual native units plus fixture. Baseline generated declarations/strategies omitted exactly as recorded; current other source/header contracts retained in actual reference/imported closure. Missing network/protocol callees, standard libc contracts, model warnings and ordinary caller cuts remain unresolved.','reviewed':False,'accepted':False,'certified':False};a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'baseline_units':len(baseline),'formal_units':len(actual),'omitted':len(omitted),'generated_contracts':len(interfaces),'native_units':len(native),'formal_only':len(extra)}))
