"""Bounded four-descriptor dependency control for the multipart CRC candidate."""
import argparse,pathlib,json,sys,shlex,re,csv,collections,subprocess,hashlib
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--parent',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();parent=args.parent.resolve();d=args.out.resolve();d.mkdir();view=d/'view';(view/'core').mkdir(parents=True);data=r'{ ((uint8_t*)buffer->chunk[a].address)[j] | integer a,j; 0<=a<buffer->chunkCount && 0<=j<buffer->chunk[a].length }';ranges=['((uint8_t*)buffer->chunk['+str(i)+'].address)[0 .. buffer->chunk['+str(i)+'].length-1]' for i in range(4)]
for name in ['core/ethernet_misc.c','core/ethernet_misc.h']:
 s=(parent/'view'/name).read_text();old=s;assert s.count(data)==2;s=s.replace('indirect:'+data,','.join('indirect:'+x for x in ranges)).replace(data,','.join(ranges));i=s.index('uint32_t ethCalcCrcEx(');a=s.rfind('/*@',0,i)+3;s=s[:a]+'\n requires length>0 && buffer->chunkCount>0 ==> buffer->chunkCount==4;'+s[a:];assert v.verify.tokens(old)==v.verify.tokens(s);s=s.replace(str(parent/'view/core/ethernet_misc.h'),str(view/'core/ethernet_misc.h'));(view/name).write_text(s)
entry=d/'entry.c';entry.write_text((parent/'entry.c').read_text().replace(str(parent/'view/core/ethernet_misc.c'),str(view/'core/ethernet_misc.c')));native=r/'proof/frama-c/codebase/out-ethernet-crc-buffer-baseline/core__ethernet_misc.c/native-command.txt';check=d/'native-entry.c';check.write_text(entry.read_text().replace('#include <__fc_builtin.h>','extern int Frama_C_interval(int min,int max);\nextern unsigned Frama_C_unsigned_int_interval(unsigned min,unsigned max);'))
extra={pathlib.Path(__file__),entry,check,native,parent/'entry.c',parent/'eva/command.json',parent/'combined/command.json'}|set(view.rglob('*.[ch]'))|set((parent/'view').rglob('*.[ch]'))|set(pathlib.Path('/opt/frama-c/share/frama-c/share/libc').rglob('*.h'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before)
try:
 a=shlex.split(native.read_text());a[-1]=str(check);a[1:1]=['-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration'];v.command_run(a,d,'native-entry');a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[1:1]=['-E','-P'];old=subprocess.check_output(a);a[-1]=str(view/'core/ethernet_misc.c');new=subprocess.check_output(a);assert old==new;v.write_json(d/'native.json',{'preprocessing_identical':True,'sha256':hashlib.sha256(new).hexdigest()})
 for mode in ['eva','combined']:
  a=json.load((parent/mode/'command.json').open());i=a.index('-eva');a[i:i]=['-eva-slevel','200','-from-verbose','2'];a=[x.replace(str(parent/'entry.c'),str(entry)).replace(str(parent/'eva/'),str(d/'eva/')).replace(str(parent/'combined/'),str(d/'combined/')) if isinstance(x,str) else x for x in a];v.command_run(a,d/mode)
  p=d/mode/'properties.csv'
  if p.exists():
   rs=[x for x in csv.DictReader(p.open(),delimiter='\t') if x['function'] in ['ethCalcCrcEx','proofEvaGeneratedEntry']];v.write_json(d/mode/'properties.json',rs);print(mode,collections.Counter(x['status'] for x in rs),flush=True)
  p=d/mode/'report.json'
  if p.exists():
   g=json.load(p.open());assert g;assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/mode/'command.log').read_text())==[str(len(g))];print(mode,sum(x['passed'] for x in g),len(g),flush=True)
finally:
 after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);assert before==after
