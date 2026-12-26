"""Replay actual inlined IP dispatch callers with Eva/WP and reject false success assertions."""
import argparse,pathlib,sys,shlex,json,csv,collections,subprocess,concurrent.futures,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--proof-run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--unknown',action='store_true');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();view=args.proof_run.resolve()/'view';mc=view/'mib_common.c';oc=view/'oid.c';jobs=[]
for fn in (['mibEncodeIpAddr'] if args.unknown else ['mibEncodeIpAddr','mibDecodeIpAddr']):
 d=w/fn;d.mkdir();entry=d/'entry.c';enc='Encode' in fn;lines=[f'#include "{mc}"','#include <__fc_builtin.h>','#include <stdint.h>','void proofEvaGeneratedEntry(void) {',' error_t e;']
 if args.unknown:
  lines+=[' IpAddr partial;partial.length=(size_t)Frama_C_unsigned_long_long_interval(17,SIZE_MAX);uint8_t bytes[8];size_t pos=0;',
   ' e=mibEncodeIpAddr(bytes,2,&pos,&partial);',
   ' /*@ assert arbitrary_unknown: e==NO_ERROR && pos==2 && bytes[0]==0 && bytes[1]==0; */',
   ' pos=0;e=mibEncodeIpAddr(bytes,2,&pos,&IP_ADDR_ANY);',
   ' /*@ assert readonly_source: e==NO_ERROR && pos==2 && bytes[0]==0 && bytes[1]==0; */',
   ' partial.length=3;e=mibEncodeIpAddr(bytes,5,&partial.length,&partial);',
   ' /*@ assert metadata_cursor: e==NO_ERROR && partial.length==5 && bytes[3]==0 && bytes[4]==0; */',
   ' partial.length=SIZE_MAX;pos=0;e=mibEncodeIpAddr((uint8_t *)&partial.length,2,&pos,&partial);',
   ' /*@ assert metadata_output: e==NO_ERROR && pos==2 && ((uint8_t *)&partial.length)[0]==0 && ((uint8_t *)&partial.length)[1]==0; */',
   ' /*@ assert deliberately_false: e==ERROR_BUFFER_OVERFLOW; */']
 elif enc:
  lines+=[' IpAddr partial;partial.length=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);const size_t p=0;',
   ' e=mibEncodeIpAddr(NULL,0,(size_t *)&p,&partial);',
   ' /*@ assert arbitrary_family: e==ERROR_BUFFER_OVERFLOW && p==0 && !\\initialized(&partial.ipv6Addr.b[0]); */',
   ' e=mibEncodeIpAddr(NULL,0,(size_t *)&IP_ADDR_ANY.length,&IP_ADDR_ANY);',
   ' /*@ assert readonly_metadata: e==ERROR_BUFFER_OVERFLOW && IP_ADDR_ANY.length==0; */',
   ' const size_t high=SIZE_MAX-1;e=mibEncodeIpAddr(NULL,SIZE_MAX-1,(size_t *)&high,&partial);',
   ' /*@ assert high_position: e==ERROR_BUFFER_OVERFLOW && high==SIZE_MAX-1; */',
   ' /*@ assert deliberately_false: e==NO_ERROR; */']
 else:
  lines+=[' const size_t p=(size_t)Frama_C_unsigned_long_long_interval(0,SIZE_MAX);',
   ' e=mibDecodeIpAddr(NULL,0,(size_t *)&p,NULL);',
   ' /*@ assert arbitrary_empty: e==ERROR_INSTANCE_NOT_FOUND; */',
   ' IpAddr fresh;e=mibDecodeIpAddr(NULL,0,(size_t *)&p,&fresh);',
   ' /*@ assert fresh_untouched: e==ERROR_INSTANCE_NOT_FOUND && !\\initialized(&fresh.length); */',
   ' e=mibDecodeIpAddr((const uint8_t *)&IP_ADDR_ANY,0,(size_t *)&IP_ADDR_ANY.length,(IpAddr *)&IP_ADDR_ANY);',
   ' /*@ assert global_aliases: e==ERROR_INSTANCE_NOT_FOUND && IP_ADDR_ANY.length==0; */',
   ' const size_t high=SIZE_MAX;e=mibDecodeIpAddr(NULL,SIZE_MAX,(size_t *)&high,NULL);',
   ' /*@ assert maximum: e==ERROR_INSTANCE_NOT_FOUND && high==SIZE_MAX; */',
   ' /*@ assert deliberately_false: e==NO_ERROR; */']
 lines+=['}'];entry.write_text('\n'.join(lines)+'\n')
 src=run/'mibs__mib_common.c/mibDecodeIndex/eva/mibDecodeIndex/command.txt';a=shlex.split(src.read_text());a=[str(entry) if x.endswith('/entry.c') else str(oc) if x=='../CycloneCRYPTO/encoding/oid.c' else x for x in a];helper='oidEncodeSubIdentifier' if enc else 'oidDecodeSubIdentifier'
 for flag in ['-rte-select','-rte-initialized']:a[a.index(flag)+1]=fn+','+helper
 i=a.index('-then');a[i:i]=['core/ip.c','-inline-calls',helper];
 if args.unknown:a[a.index('-then'):a.index('-then')]=['-ulevel','1']
 for flag in ['-rte-select','-rte-initialized']:a[a.index(flag)+1]=fn
 a[a.index('-save')+1]=str(d/'eva.sav');a[a.index('-report-csv')+1]=str(d/'eva-properties.csv');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns','-eva-split-return-function',fn+':full','-eva-split-return-function',helper+':full'];wp=args.proof_run.resolve()/fn/'command.json';c=json.load(wp.open());c=['-no-eva']+c[c.index('-wp'):];c.remove('-wp-rte');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(d/'report.json');c[c.index('-wp-session')+1]=str(d/'session');c+=['-then','-report','-report-csv',str(d/'properties.csv')];a+=['-then']+c;jobs.append((fn,d,src,entry,a,wp))
def task(job):
 fn,d,src,entry,a,wp=job;extra={src,entry,wp,run/'why3.conf',run/'run-inputs.json',run/'mibs__mib_common.c/config/net_config.h',pathlib.Path(__file__)}|set(view.glob('*.[ch]'));before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:v.command_run(a,d)
 except (RuntimeError,subprocess.TimeoutExpired) as e:status['error']=str(e)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
 if (d/'properties.csv').exists():
  g=json.load((d/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/'command.log').read_text())==[str(len(g))];print(fn,'WP',sum(x['passed'] for x in g),len(g),flush=True);v.write_json(d/'wp-result.json',{'goals':g})
  rs=list(csv.DictReader((d/'properties.csv').open(),delimiter='\t'));cs=[x for x in rs if x['function']=='proofEvaGeneratedEntry' and x['property kind']=='user assertion'];fr=[x for x in rs if x['function']==fn and x['property kind']=='from clause'];pre=[x for x in rs if x['function']=='proofEvaGeneratedEntry' and 'precondition' in x['property kind']];assigns=[x for x in rs if x['function']==fn and x['property kind']=='assigns clause' and x['property']==r'assigns \nothing;'];v.write_json(d/'result.json',{'controls':cs,'from':fr,'assigns_nothing':assigns,'preconditions':pre,'checks':rs});assert args.unknown or (len(assigns)==1 and assigns[0]['status']=='Valid');assert cs and sum(x['status']=='Invalid or unreachable' for x in cs)==1;assert all(x['status'] in ['Valid','Invalid or unreachable'] for x in cs);assert pre and all(x['status']=='Valid' for x in pre);assert all(x['status'] in ['Valid','Dead','Invalid or unreachable'] for x in rs if x['function'] in [fn,'proofEvaGeneratedEntry']);assert all(x['passed'] for x in g);print(fn,collections.Counter(x['status'] for x in cs),flush=True)
 else:raise RuntimeError((fn,status))
with concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(task,jobs))
