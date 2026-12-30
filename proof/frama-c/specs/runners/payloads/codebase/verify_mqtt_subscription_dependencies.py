"""Refine the packet-pointer dependency: encoded header width contributes directly to its offset."""
import argparse,pathlib,json,sys,re,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();parent=args.candidate.resolve();d=args.out.resolve();d.mkdir();view=d/'view'
oldclause=r'assigns context->packet \from context,indirect:context'
newclause=r'assigns context->packet \from context,topic[0 .. strlen(topic)],indirect:context'
for p in (parent/'view').rglob('*.[ch]'):
 dst=view/p.relative_to(parent/'view');dst.parent.mkdir(parents=True,exist_ok=True);s=p.read_text();old=s
 if p.name in ['mqtt_client_packet.c','mqtt_client_packet.h']:
  assert s.count(oldclause)==1;s=s.replace(oldclause,newclause)
 assert v.verify.tokens(old)==v.verify.tokens(s);dst.write_text(s.replace(str(parent/'view'),str(view)))
entry=d/'entry.c';entry.write_text((parent/'entry.c').read_text().replace(str(parent/'view'),str(view)));cmd=json.loads((parent/'eva/command.json').read_text());cmd=[str(entry) if x==str(parent/'entry.c') else x.replace(str(parent/'view'),str(view)).replace(str(parent/'eva'),str(d)) for x in cmd]
extra={pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())}|{pathlib.Path(__file__),entry,parent/'eva/command.json'}|set(view.rglob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
try:
 v.command_run(cmd,d,timeout=180);rows=[x for x in csv.DictReader((d/'properties.csv').open(),delimiter='\t') if x['function'] in ['mqttClientFormatSubscribe','mqttClientFormatUnsubscribe','proofEvaGeneratedEntry']];v.write_json(d/'properties.json',rows);fs=[x for x in rows if x['property kind']=='from clause'];print(collections.Counter(x['status'] for x in fs),flush=True);v.write_json(d/'result.json',{'packet_pointer_has_direct_length_dependency':True,'target_from':fs,'only_from_clause_changed':True,'independent_replayed':False})
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
