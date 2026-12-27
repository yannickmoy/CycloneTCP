"""Check identifier output dependencies in isolated finite caller lengths."""
import argparse,pathlib,json,sys,csv,collections,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();parent=args.candidate.resolve();d=args.out.resolve();d.mkdir();source=(parent/'entry.c').read_text();cases=re.findall(r' \{ MqttClientContext context; char source\[\]=.*?\n\}',source,re.S);assert len(cases)==26;lengths=list(range(25))+[64];entries={}
for n,body in zip(lengths,cases):
 nd=d/str(n);nd.mkdir();entry=nd/'entry.c';entry.write_text('#include "'+str(parent/'view/mqtt/mqtt_client.c')+'"\nvoid proofEvaGeneratedEntry(void) {\n'+body+r' /*@ assert deliberately_false: \false; */'+'\n}\n');entries[n]=entry
extra={pathlib.Path(__file__),parent/'entry.c',parent/'eva/command.json',pathlib.Path('/opt/frama-c/share/frama-c/share/libc/string.c')}|set(entries.values())|set((parent/'view').rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);results={}
try:
 for n in [1,23]+[n for n in lengths if n not in [1,23]]:
  nd=d/str(n);a=json.loads((parent/'eva/command.json').read_text());a=[str(entries[n]) if x==str(parent/'entry.c') else x.replace(str(parent/'eva'),str(nd)) for x in a];i=a.index('-then',a.index('-eva'));a[i:i]=['-eva-min-loop-unroll','24','-eva-slevel','100'];v.command_run(a,nd,timeout=120);rows=[x for x in csv.DictReader((nd/'properties.csv').open(),delimiter='\t') if x['function'] in ['mqttClientSetIdentifier','proofEvaGeneratedEntry']];v.write_json(nd/'properties.json',rows);fs=[x for x in rows if x['property kind']=='from clause'];pre=[x for x in rows if x['property kind'].startswith('precondition of mqttClientSetIdentifier')];assert len(pre)==4 and all(x['status']=='Valid' for x in pre);results[str(n)]={'from':fs,'preconditions':pre};print('Length',n,'From',[(x['status'],x['property']) for x in fs],flush=True)
  if any(x['status']!='Valid' for x in fs):print('Dependency gap remains in isolated call; retaining this diagnostic.',flush=True);break
 v.write_json(d/'result.json',{'lengths':results,'complete_26_length_replay':len(results)==26,'all_reported_from_valid':all(x['status']=='Valid' for v_ in results.values() for x in v_['from'])})
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
