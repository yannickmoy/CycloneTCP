"""Check local Bytes candidate obligations, retaining every prover outcome.

This never selects the candidate for a production proof. Imported theory facts
remain dependencies; any unresolved module prevents a complete review claim.
"""
import argparse,collections,concurrent.futures,hashlib,json,pathlib,re,shutil,subprocess,time
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--config',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--modules',nargs='+',default=['ValueCodec','InitCodec','Offset','RWBytes','ValueBlockRW','InitBlockRW','MemBytes']);p.add_argument('--prover',default='CVC5,1.2.1,');p.add_argument('--timeout',type=int,default=2);p.add_argument('--jobs',type=int,default=2);args=p.parse_args();candidate=args.candidate.resolve();config=args.config.resolve();out=args.out.resolve();out.mkdir();theory=candidate/'wp/why3/frama_c_wp/membytes_le.mlw';library=candidate/'wp/why3';source=theory.read_text();modules=re.findall(r'^module (\w+)',source,re.M);assert len(args.modules)==len(set(args.modules)) and set(args.modules)<=set(modules);why3=pathlib.Path(shutil.which('why3')).resolve();datadir=pathlib.Path(subprocess.check_output([str(why3),'--print-datadir'],text=True).strip());installed=pathlib.Path('/opt/frama-c/share/frama-c/share/wp/why3/frama_c_wp/membytes_le.mlw');paths={pathlib.Path(__file__).resolve(),config,theory,why3,installed,candidate/'candidate.json'}|{x for x in (candidate/'wp').rglob('*') if x.is_file()}|{x for folder in ['stdlib','drivers'] for x in (datadir/folder).rglob('*') if x.is_file()}|{x for x in datadir.glob('*prover*') if x.is_file()};paths|={pathlib.Path(x).resolve() for x in re.findall(r'^path = "([^"]+)"',config.read_text(),re.M)}
def hashes():return {str(x):hashlib.sha256(x.read_bytes()).hexdigest() for x in sorted(paths)}
def write(path,value):path.write_text(json.dumps(value,indent=2)+'\n')
before=hashes();write(out/'inputs-before.json',before)
def invoke(a,d,label,timeout=900):
 write(d/(label+'-argv.json'),a);start=time.monotonic()
 with (d/(label+'-stdout.log')).open('w') as stdout,(d/(label+'-stderr.log')).open('w') as stderr:
  try:returncode=subprocess.run(a,stdout=stdout,stderr=stderr,timeout=timeout).returncode
  except subprocess.TimeoutExpired:returncode='wall_timeout'
 record={'exit_code':returncode,'seconds':time.monotonic()-start};write(d/(label+'-process.json'),record);return record
base=[str(why3),'prove','-C',str(config),'-L',str(library)];typed=invoke(base+['--type-only',str(theory)],out,'type-check',120);assert typed['exit_code']==0
write(out/'versions.json',{'why3':subprocess.check_output([str(why3),'--version'],text=True).strip(),'configured_provers':config.read_text(),'prover_selection':args.prover})
def check(module):
 d=out/module;d.mkdir();a=base+['--json','-P',args.prover,'-t',str(args.timeout),'-a','split_vc',str(theory),'-T',module];process=invoke(a,d,'prove');text=(d/'prove-stdout.log').read_text();decoder=json.JSONDecoder();results=[];pos=0
 try:
  while pos<len(text):
   while pos<len(text) and text[pos].isspace():pos+=1
   if pos==len(text):break
   value,pos=decoder.raw_decode(text,pos);assert 'prover-result' in value and 'term' in value;results.append(value)
  parse_error=None
 except (ValueError,AssertionError) as error:parse_error=str(error) or 'Unexpected output schema'
 counts=dict(collections.Counter(x['prover-result']['answer'] for x in results));record={'module':module,'process':process,'results':results,'answer_counts':counts,'parse_error':parse_error};write(d/'result.json',record);print(module,len(results),counts,'exit',process['exit_code'],flush=True);return record
with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as executor:results=list(executor.map(check,args.modules))
after=hashes();write(out/'inputs-after.json',after);assert before==after;write(out/'result.json',{'scope':__doc__,'inputs_unchanged':True,'modules':results,'answer_counts':dict(collections.Counter(x['prover-result']['answer'] for module in results for x in module['results'])),'production_model_adopted':False});print('Candidate obligation review recorded; production model unchanged.',flush=True)
