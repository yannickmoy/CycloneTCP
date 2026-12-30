"""Check netGetRand with the actual generator inlined and both generator contracts removed."""
import argparse,pathlib,json,sys,re,shutil,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--parent',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--negative',action='store_true');args=p.parse_args();parent=args.parent.resolve();w=args.out.resolve();w.mkdir();view=w/'view';shutil.copytree(parent/'view',view);(view/'core').mkdir()
for file in view.rglob('*.[ch]'):file.write_text(file.read_text().replace(str(parent/'view'),str(view)))
def replace_contract(s,fn,c):
 i=s.index('uint32_t '+fn+'(');aa=s.rfind('/*@',0,i);z=s.index('*/',aa)+2;assert not s[z:i].strip();return s[:aa]+c+s[i:]
s=(r/'core/net_misc.h').read_text();changed=replace_contract(s,'netGenerateRand','/* Actual body is inlined without a summary. */\n');assert v.verify.tokens(s)==v.verify.tokens(changed);(view/'core/net_misc.h').write_text(changed)
s=(r/'core/net.h').read_text();s=s.replace('#include "core/net_misc.h"','#include "'+str(view/'core/net_misc.h')+'"');(view/'core/net.h').write_text(s)
p=view/'profile.h';p.write_text(p.read_text().replace('#include "core/net.h"','#include "'+str(view/'core/net.h')+'"'));p=view/'helpers.c';p.write_text(replace_contract(p.read_text(),'netGenerateRand','/* Actual body is inlined without a summary. */\n'))
if args.negative:
 for rel in ['core/net.h','helpers.c']:
  p=view/rel;s=p.read_text();i=s.index('uint32_t netGetRand(');aa=s.rfind('/*@',0,i);z=s.index('*/',aa)+2;c=s[aa:z];c=c.replace(r'ensures \initialized(context->randState.s + (0 .. 35));',r'ensures negative_wrapper: \false;');s=s[:aa]+c+s[z:];p.write_text(s)
unit=w/'unit.c';unit.write_text((parent/'unit.c').read_text().replace(str(parent/'view'),str(view)))
cmd=[x.replace(str(parent/'unit.c'),str(unit)) for x in json.loads((parent/'independent/command.json').read_text())];cmd[cmd.index('-wp-fct')+1]='netGetRand';cmd[cmd.index('-rte-initialized')+1]='netGetRand';cmd[cmd.index('-inline-calls')+1]=cmd[cmd.index('-inline-calls')+1]+',netGenerateRand';cmd[cmd.index('-wp-report-json')+1]=str(w/'report.json');cmd[cmd.index('-wp-session')+1]=str(w/'session')
if args.negative:cmd+=['-wp-prop','negative_wrapper']
profile=next(pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text()) if k.endswith('modbus__modbus_client.c/native-command.txt'));an=shlex.split(profile.read_text());an.remove('-fsyntax-only');an[1:1]=['-E','-P'];an[-1]=str(parent/'unit.c');old=subprocess.check_output(an,text=True);an[-1]=str(unit);new=subprocess.check_output(an,text=True);assert v.verify.tokens(old)==v.verify.tokens(new);v.write_json(w/'source-audit.json',{'complete_native_preprocessed_tokens_identical':True,'removed_generator_contract_copies':2,'executable_helpers_unchanged':True})
extra={pathlib.Path(__file__),unit}|set(view.rglob('*.[ch]'))|{pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 v.command_run(cmd,w,timeout=180);g=json.loads((w/'report.json').read_text());assert g and len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'command.log').read_text())==[str(len(g))];assert 'Statement specifications not yet supported' not in (w/'command.log').read_text();v.write_json(w/'result.json',{'goals':g,'negative':args.negative});print('Wrapper',sum(x['passed'] for x in g),len(g),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
