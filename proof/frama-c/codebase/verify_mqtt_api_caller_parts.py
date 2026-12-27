"""Split inactive-state caller assertions to identify which relational or initialization facts remain open."""
import argparse,pathlib,json,sys,re,csv,collections,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--function',choices=['Subscribe','Unsubscribe','Ping','PublishEx'],required=True);args=p.parse_args();parent=args.candidate.resolve();d=args.out.resolve();d.mkdir();fn='mqttClient'+args.function;s=(parent/'entry.c').read_text();old=s
count=0
def split(m):
 global count
 parts=m[2].split(' && ');count+=len(parts);return '\n'.join('/*@ assert '+m[1]+'_part'+str(i)+': '+x.strip()+'; */' for i,x in enumerate(parts))
s=re.sub(r'/\*@ assert (inactive_\w+): ([^;]+); \*/',split,s);assert count;assert v.verify.tokens(old)==v.verify.tokens(s);entry=d/'entry.c';entry.write_text(s);strict=d/'strict.c';strict.write_text(s.replace('#include <__fc_builtin.h>','extern int Frama_C_interval(int min,int max);\nextern unsigned int Frama_C_unsigned_int_interval(unsigned int min,unsigned int max);\nextern unsigned long long Frama_C_unsigned_long_long_interval(unsigned long long min,unsigned long long max);\nextern void Frama_C_make_unknown(char *p,size_t l);'))
jobs=[]
for mode in ['eva','combined']:
 src=parent/mode/'command.json';cmd=json.loads(src.read_text());cmd=[str(entry) if x==str(parent/'entry.c') else x.replace(str(parent/'eva'),str(d/'eva')).replace(str(parent/'combined'),str(d/'combined')) for x in cmd];jobs.append((mode,cmd))
base=b/'out-mqtt-api-inactive-baseline/mqtt__mqtt_client.c/native-command.txt';extra={pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())}|{entry,strict,base,pathlib.Path(__file__),parent/'eva/command.json',parent/'combined/command.json'};before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
try:
 cc=shlex.split(base.read_text());cc[-1]=str(strict);cc[1:1]=['-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration'];v.command_run(cc,d,'strict')
 for mode,cmd in jobs:
  v.command_run(cmd,d/mode,timeout=180);rs=[x for x in csv.DictReader((d/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(d/mode/'properties.json',rs);print(mode,collections.Counter((x['property kind'],x['status']) for x in rs),flush=True)
  if (d/mode/'report.json').exists():
   g=json.loads((d/mode/'report.json').read_text());print(sum(x['passed'] for x in g),len(g),flush=True)
   for x in g:
    if not x['passed']:print(x['goal'],flush=True)
 v.write_json(d/'result.json',{'split_assertions':count,'target_view_unchanged':True,'caller_executable_tokens_unchanged':True})
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
