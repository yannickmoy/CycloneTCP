"""Validate specialized early-error callers and reject false success assertions."""
import argparse,pathlib,sys,shlex,json,csv,collections,subprocess,concurrent.futures
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=args.proof_run.resolve()/'view';mc=view/'mib_common.c';oc=view/'oid.c';jobs=[]
for fn in ['mibEncodeMacAddr','mibDecodeMacAddr','mibEncodePhysAddr','mibDecodePhysAddr']:
 d=w/fn;d.mkdir();entry=d/'entry.c';enc='Encode' in fn;phys='Phys' in fn;expected='ERROR_BUFFER_OVERFLOW' if enc else 'ERROR_INSTANCE_NOT_FOUND';lines=[f'#include "{mc}"','#include <__fc_builtin.h>','#include <stdint.h>','void proofEvaGeneratedEntry(void) {',' error_t e;']
 if enc:
  if phys:lines+=[' const size_t p=0;',' e=mibEncodePhysAddr(NULL,0,(size_t *)&p,NULL);',' /*@ assert genuine: e==ERROR_BUFFER_OVERFLOW && p==0; */']
  else:lines+=[' MacAddr partial;partial.b[0]=(uint8_t)Frama_C_interval(0,255);const size_t p=0;',' e=mibEncodeMacAddr(NULL,0,(size_t *)&p,&partial);',' /*@ assert genuine: e==ERROR_BUFFER_OVERFLOW && p==0 && !\\initialized(&partial.b[1]); */',' partial.b[0]=255;',' e=mibEncodeMacAddr(NULL,1,(size_t *)&p,&partial);',' /*@ assert two_byte_rejection: e==ERROR_BUFFER_OVERFLOW && p==0; */',' const size_t wrapped=SIZE_MAX;',' e=mibEncodeMacAddr(NULL,0,(size_t *)&wrapped,&partial);',' /*@ assert rejecting_wrap: e==ERROR_BUFFER_OVERFLOW && wrapped==SIZE_MAX; */']
 else:
  lines+=[' const size_t p=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);',f' e={fn}(NULL,0,(size_t *)&p,NULL);',f' /*@ assert genuine: e=={expected}; */',' MacAddr fresh;',f' e={fn}(NULL,0,(size_t *)&p,&fresh);',f' /*@ assert fresh_untouched: e=={expected} && !\\initialized(&fresh.b[0]); */',' const size_t high=SIZE_MAX;',f' e={fn}(NULL,SIZE_MAX,(size_t *)&high,NULL);',f' /*@ assert maximum: e=={expected} && high==SIZE_MAX; */']
 lines+=[' /*@ assert deliberately_false: e==NO_ERROR; */','}'];entry.write_text('\n'.join(lines)+'\n')
 src=run/'mibs__mib_common.c/mibDecodeIndex/eva/mibDecodeIndex/command.txt';a=shlex.split(src.read_text());a=[str(entry) if x.endswith('/entry.c') else str(oc) if x=='../CycloneCRYPTO/encoding/oid.c' else x for x in a];helper='oidEncodeSubIdentifier' if enc else 'oidDecodeSubIdentifier'
 for flag in ['-rte-select','-rte-initialized']:a[a.index(flag)+1]=fn+','+helper
 a[a.index('-save')+1]=str(d/'eva.sav');a[a.index('-report-csv')+1]=str(d/'properties.csv');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-split-return-function',fn+':full','-eva-split-return-function',helper+':full'];jobs.append((fn,d,src,entry,a))
def task(job):
 fn,d,src,entry,a=job;extra={src,entry,pathlib.Path(__file__)}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
 if (d/'properties.csv').exists():
  rs=list(csv.DictReader((d/'properties.csv').open(),delimiter='\t'));cs=[x for x in rs if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='user assertion'];fr=[x for x in rs if x['function']==fn and x['property kind']=='from clause'];pre=[x for x in rs if x['function']=='proofEvaGeneratedEntry' and 'precondition' in x['property kind']];assigns=[x for x in rs if x['function']==fn and x['property kind']=='assigns clause'];assert len(assigns)==1 and assigns[0]['status']=='Valid';assert cs and sum(x['status']=='Invalid or unreachable' for x in cs)==1;assert all(x['status'] in ['Valid','Invalid or unreachable'] for x in cs);assert pre and all(x['status']=='Valid' for x in pre);v.write_json(d/'result.json',{'controls':cs,'from':fr,'assigns_nothing':assigns,'preconditions':pre,'checks':rs});print(fn,collections.Counter(x['status'] for x in cs),'From',collections.Counter(x['status'] for x in fr),flush=True)
 else:raise RuntimeError((fn,status))
with concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(task,jobs))
