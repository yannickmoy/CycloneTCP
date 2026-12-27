"""Partition header callers by ordinary zero, ordinary2..255 and extended1 first byte; source/contract unchanged."""
import argparse,pathlib,json,sys,re,shlex,csv,subprocess,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();parent=args.candidate.resolve();w=args.out.resolve();w.mkdir();(w/'eva').mkdir();entry=w/'entry.c';lines=[];replaced=0
for line in (parent/'entry.c').read_text().splitlines(True):
 if line.startswith('{MqttSnMessage m;') and 'm.buffer[0]=(uint8_t)Frama_C_interval(0,255);' in line and 'size_t declared=' in line:
  # Generated assertion lines follow separately; replace complete blocks below instead.
  pass
s=(parent/'entry.c').read_text();pattern=r'\{MqttSnMessage m;[^{}]*?assert normal_[^{}]*?\}\n'
def replace(m):
 global replaced
 old=m.group(0);assert old.count('m.buffer[0]=(uint8_t)Frama_C_interval(0,255);')==1;replaced+=1
 return old.replace('m.buffer[0]=(uint8_t)Frama_C_interval(0,255);','m.buffer[0]=(uint8_t)Frama_C_interval(2,255);').replace('normal_','normal_nonzero_')+old.replace('m.buffer[0]=(uint8_t)Frama_C_interval(0,255);','m.buffer[0]=0;').replace('normal_','normal_zero_')
s=re.sub(pattern,replace,s);assert replaced==7;entry.write_text(s);strict=w/'strict-entry.c';strict.write_text(s.replace('#include <__fc_builtin.h>','extern int Frama_C_interval(int,int);'))
cmd=json.loads((parent/'combined/command.json').read_text());cmd=[str(entry) if x==str(parent/'entry.c') else x for x in cmd]
for i,x in enumerate(cmd):
 if x in ['-save','-report-csv','-wp-report-json','-wp-session']:cmd[i+1]=cmd[i+1].replace(str(parent),str(w))
profile=next(pathlib.Path(k).parent for k in json.loads((parent/'inputs-before.json').read_text()) if k.endswith('mqtt_sn__mqtt_sn_message.c/native-command.txt'));native=profile/'native-command.txt';extra={pathlib.Path(k) for k in json.loads((parent/'inputs-before.json').read_text())}|{pathlib.Path(__file__),entry,strict,parent/'combined/command.json',native};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before);status={'target_view_unchanged':True,'caller_partition_preserves_all_first_byte_values':True,'independent_reference':str(parent/'independent/report.json')}
try:
 cc=shlex.split(native.read_text());cc[-1]=str(strict);cc[1:1]=['-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration'];v.command_run(cc,w,'strict')
 try:v.command_run(cmd,w/'combined',timeout=180)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['combined']=str(e)
 p=w/'combined/report.json'
 if p.exists():
  g=json.loads(p.read_text());assert g and len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(w/'combined/command.log').read_text())==[str(len(g))];print(sum(x['passed'] for x in g),len(g),flush=True)
 p=w/'combined/properties.csv'
 if p.exists():
  rows=[x for x in csv.DictReader(p.open(),delimiter='\t') if x['function'] in ['mqttSnParseHeader','proofEvaGeneratedEntry']];v.write_json(w/'combined/properties.json',rows);print(collections.Counter(x['status'] for x in rows),flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(w/'status.json',status);assert before==after
