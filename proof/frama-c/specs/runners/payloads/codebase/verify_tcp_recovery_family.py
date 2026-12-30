"""Merge independently investigated recovery contracts, then replay all three bodies and their actual helper."""
import argparse,pathlib,json,sys,re,shlex,subprocess,csv,collections,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--proof-root',type=pathlib.Path,required=True);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();root=args.proof_root.resolve();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=w/'view';view.mkdir();profile=run/'core__net.c';pairs=[('retransmit','tcpFastRetransmit'),('recovery','tcpFastRecovery'),('loss','tcpFastLossRecovery')];functions=[fn for _,fn in pairs]+['tcpRetransmitSegment']
def contract(s,fn):
 i=s.index('void '+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();return start,end,s[start:end]
for file in ['tcp_misc.c','tcp_misc.h']:
 source=(r/'core'/file).read_text();s=(root/'retransmit-first/view'/file).read_text().replace(str(root/'retransmit-first/view/tcp_misc.h'),'core/tcp_misc.h')
 for name,fn in pairs:
  candidate=(root/(name+'-first')/'view'/file).read_text();_,_,spec=contract(candidate,fn);start,end,_=contract(s,fn);s=s[:start]+spec+s[end:]
 assert v.verify.tokens(source)==v.verify.tokens(s)
 if file.endswith('.c'):s=s.replace('#include "core/tcp_misc.h"',f'#include "{view/"tcp_misc.h"}"')
 (view/file).write_text(s)
native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]='core/tcp_misc.c';old=subprocess.check_output(native,cwd=r);native[-1]=str(view/'tcp_misc.c');new=subprocess.check_output(native,cwd=r);assert old==new;v.write_json(w/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
entry=w/'entry.c';body=''
for name,fn in pairs:
 s=(root/(name+'-first')/'entry.c').read_text();s=s.split('void proofEvaGeneratedEntry(void) {',1)[1].rsplit('}',1)[0];s=s.replace(r'/*@ assert deliberately_false: \false; */','');s=re.sub(r'assert (\w+):',lambda m:'assert '+name+'_'+m[1]+':',s);body+='{\n'+s+'\n}\n'
entry.write_text('#include "'+str(view/'tcp_misc.c')+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void){\n'+body+r'/*@ assert deliberately_false: \false; */'+'\n}\n')
base=root/'retransmit-first';a=json.load((base/'independent/command.json').open());a=[str(view/'tcp_misc.c') if x==str(base/'view/tcp_misc.c') else x for x in a]
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=','.join(functions)
a[a.index('-wp-report-json')+1]=str(w/'independent/report.json');a[a.index('-wp-session')+1]=str(w/'independent/session')
ev=json.load((base/'eva/command.json').open());ev=[str(entry) if x==str(base/'entry.c') else x for x in ev]
for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=','.join(functions)
ev[ev.index('-report-csv')+1]=str(w/'eva/properties.csv');ev[ev.index('-save')+1]=str(w/'eva/eva.sav')
extra={pathlib.Path(__file__),entry,profile/'native-command.txt',profile/'config/net_config.h',run/'run-inputs.json',run/'why3.conf'}|set(view.glob('*.[ch]'))
for name,fn in pairs:extra|=set((root/(name+'-first')/'view').glob('*.[ch]'))|{root/(name+'-first')/'independent/report.json',root/(name+'-first')/'independent/command.json',root/(name+'-first')/'entry.c'}
extra.add(base/'eva/command.json');before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 status={}
 for mode,cmd in [('eva',ev),('independent',a)]:
  try:v.command_run(cmd,w/mode)
  except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
  if mode=='eva' and (w/'eva/properties.csv').exists():
   rs=[x for x in csv.DictReader((w/'eva/properties.csv').open(),delimiter='\t') if x['function'] in functions+['proofEvaGeneratedEntry']];v.write_json(w/'eva/result.json',{'checks':rs});print('Eva',collections.Counter(x['status'] for x in rs),flush=True)
  if mode=='independent' and (w/mode/'report.json').exists():
   g=json.load((w/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/mode/'command.log').read_text())==[str(len(g))];v.write_json(w/mode/'result.json',{'goals':g});print('Independent',sum(x['passed'] for x in g),len(g),collections.Counter(x['function'] for x in g),flush=True)
 v.write_json(w/'status.json',status)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
