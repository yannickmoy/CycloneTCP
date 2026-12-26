"""Investigate MIB-II ICMP counters with the actual private default-context getter."""
import argparse,pathlib,sys,json,shlex,re,subprocess,hashlib,concurrent.futures,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--baseline',action='store_true');args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();target=run/'core__net.c/netSetMacAddr';profile=target.parent;config=w/'config';config.mkdir();h=config/'net_config.h';h.write_text((profile/'config/net_config.h').read_text()+'\n#undef MIB2_SUPPORT\n#define MIB2_SUPPORT ENABLED\n#undef MIB2_ICMP_GROUP_SUPPORT\n#define MIB2_ICMP_GROUP_SUPPORT ENABLED\n');file='mibs/mib2_impl_icmp.c';source=(r/file).read_text();rows=[]
for f in inventory.definitions(source):
 body=source[f['body_start']:f['end']];match=re.search(r'value->counter32 = (?:\(uint32_t\) )?context->icmpStats\.(\w+(?:\[ICMP_TYPE_\w+\])?);',body)
 if match:
  field=match.group(1);member=field.split('[')[0];assert re.search(r'uint32_t '+member+r'(?:;|\[256\];)',(r/'core/ip.h').read_text());width=32;rows.append({'function':f['name'],'field':field,'width':width})
assert len(rows)==26;v.write_json(w/'selection.json',rows)
spec=r'''/*@
 requires \initialized(&netDefaultContext);
 requires netDefaultContext!=\null;
 requires \object_pointer(netDefaultContext);
 requires \valid_read(&netDefaultContext->icmpStats.FIELD);
 requires \initialized(&netDefaultContext->icmpStats.FIELD);
 requires \valid(&value->counter32);
 terminates \true;
 exits \false;
 assigns value->counter32 \from netDefaultContext->icmpStats.FIELD,indirect:value,indirect:netDefaultContext;
 assigns \result \from \nothing;
 ensures \result==NO_ERROR;
 ensures \initialized(&value->counter32);
 ensures value->counter32==(uint32_t)\old(netDefaultContext->icmpStats.FIELD);
*/'''
def replace(s,fn,prefix,new):
 i=s.index(prefix+fn+'(');start=s.rfind('/*@',0,i);end=s.index('*/',start)+2;assert not s[end:i].strip();return s[:start]+new+'\n'+s[i:]
jobs=[]
for row in rows:
 fn,field,width=row['function'],row['field'],row['width'];d=w/fn;d.mkdir();view=d/'view';view.mkdir();net=view/'net.c';old=(r/'core/net.c').read_text();s=old if args.baseline else replace(old,'netGetDefaultContext','NetContext *','');assert v.verify.tokens(old)==v.verify.tokens(s);net.write_text(s)
 for name in [file,file[:-2]+'.h']:
  old=(r/name).read_text();new=old if args.baseline else replace(old,fn,'error_t ',spec.replace('FIELD',field));assert v.verify.tokens(old)==v.verify.tokens(new)
  if name.endswith('.c'):new=new.replace('#include "'+file[:-2]+'.h"',f'#include "{view/pathlib.Path(file).with_suffix(".h").name}"')
  (view/pathlib.Path(name).name).write_text(new)
 unit=d/'unit.c';unit.write_text(f'#include "{net}"\n#undef TRACE_LEVEL\n#include "{view/pathlib.Path(file).name}"\n');original=d/'original-unit.c';original.write_text(f'#include "core/net.c"\n#undef TRACE_LEVEL\n#include "{file}"\n')
 native=shlex.split((profile/'native-command.txt').read_text());native=[x.replace(str(profile/'config'),str(config)) for x in native];native.remove('-fsyntax-only');native[1:1]=['-E','-P'];native[-1]=str(original);old=subprocess.check_output(native,cwd=r);native[-1]=str(unit);new=subprocess.check_output(native,cwd=r);assert old==new
 for name,func in [(file,fn),('core/net.c','netGetDefaultContext')]:
  native[-1]=name;single=subprocess.check_output(native,cwd=r).decode();merged=new.decode();ss=next(x for x in inventory.definitions(single) if x['name']==func);mm=next(x for x in inventory.definitions(merged) if x['name']==func);assert v.verify.tokens(single[ss['start']:ss['end']])==v.verify.tokens(merged[mm['start']:mm['end']])
 v.write_json(d/'native.json',{'amalgamation_preprocessing_identical':True,'selected_bodies_match_separate_units':True,'sha256':hashlib.sha256(new).hexdigest()})
 if not (w/'native-macros.txt').exists():
  a=list(native);a.remove('-P');a.insert(1,'-dM');macros=subprocess.check_output(a,cwd=r).decode();(w/'native-macros.txt').write_text(macros);assert all('#define '+x+' ENABLED' in macros for x in ['IPV4_SUPPORT','ICMP_STATS_SUPPORT','MIB2_SUPPORT','MIB2_ICMP_GROUP_SUPPORT'])
 src=target/'command.txt';a=shlex.split(src.read_text());a[a.index('core/net.c')]=str(unit);a=[x.replace(str(profile/'config'),str(config)) if x.startswith('-cpp-extra-args=') else x for x in a];a=[x for x in a if not x.endswith('/interfaces/callee-contracts.c')];a[a.index('-then'):a.index('-then')]=['-inline-calls','netGetDefaultContext']
 for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=fn
 a[a.index('-wp-prover')+1]='alt-ergo,z3,cvc5';i=a.index('-wp-strategy');del a[i:i+2];a[a.index('-wp-script')+1]='init';a[a.index('-wp-report-json')+1]=str(d/'independent/report.json');a[a.index('-wp-session')+1]=str(d/'independent/session');a+=['-wp-alias-vars','netDefaultContext','-wp-print']
 entry=d/'entry.c';text=f'''#include "{unit}"
#include <__fc_builtin.h>
#include <stdint.h>
void proofEvaGeneratedEntry(void) {{
 NetContext ctx;MibVariant output;error_t e;
 ctx.icmpStats.{field}=(uint{width}_t)Frama_C_unsigned_long_long_interval(0,UINT{width}_MAX);netDefaultContext=&ctx;
 e={fn}(NULL,NULL,SIZE_MAX,&output,NULL);
 /*@ assert full_width: e==NO_ERROR && output.counter32==(uint32_t)ctx.icmpStats.{field}; */
 /*@ assert initialized_field: \\initialized(&output.counter32); */
 /*@ assert partial_context: !\\initialized(&ctx.mutex); */
'''
 if width==32:text+=f''' ctx.icmpStats.{field}=UINT32_MAX;
 e={fn}(NULL,NULL,0,(MibVariant *)&ctx.icmpStats.{field},(size_t *)&netDefaultContext);
 /*@ assert source_alias: e==NO_ERROR && ctx.icmpStats.{field}==UINT32_MAX && netDefaultContext==&ctx; */
'''
 text+=f''' static const NetContext readonly_context={{.icmpStats.{field}=UINT{width}_MAX}};
 netDefaultContext=(NetContext *)&readonly_context;
 e={fn}(NULL,(const uint8_t *)&netDefaultContext,SIZE_MAX,&output,(size_t *)&netDefaultContext);
 /*@ assert readonly_context: e==NO_ERROR && output.counter32==UINT32_MAX && netDefaultContext==&readonly_context; */
 union {{MibVariant value;size_t length;}} alias;alias.length=SIZE_MAX;ctx.icmpStats.{field}=0;netDefaultContext=&ctx;
 e={fn}(NULL,NULL,SIZE_MAX,&alias.value,&alias.length);
 /*@ assert ignored_length_alias: e==NO_ERROR && alias.value.counter32==0 && alias.length==(SIZE_MAX ^ UINT32_MAX); */
 uint32_t exact;const size_t readonly_length=SIZE_MAX;ctx.icmpStats.{field}=UINT{width}_MAX;
 e={fn}(NULL,NULL,0,(MibVariant *)&exact,(size_t *)&readonly_length);
 /*@ assert exact_member: e==NO_ERROR && exact==UINT32_MAX && readonly_length==SIZE_MAX; */
 /*@ assert deliberately_false: e==17; */
}}
''';entry.write_text(text)
 eva_src=target/'eva/netSetMacAddr/command.txt';ev=shlex.split(eva_src.read_text());ev=[str(entry) if x.endswith('/entry.c') else x.replace(str(profile/'config'),str(config)) if x.startswith('-cpp-extra-args=') else x for x in ev];ev=[x for x in ev if not x.endswith('/interfaces/callee-contracts.c') and x!='core/ethernet.c'];ev[ev.index('-main'):ev.index('-main')]=['-inline-calls','netGetDefaultContext']
 for flag in ['-rte-select','-rte-initialized']:ev[ev.index(flag)+1]=fn
 ev[ev.index('-report-csv')+1]=str(d/'eva/properties.csv');ev[ev.index('-save')+1]=str(d/'eva/eva.sav');i=ev.index('-eva');ev[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];cmds=[('eva',ev),('independent',a)]
 if not args.baseline:
  c=['-no-eva']+a[a.index('-wp'):];c.remove('-wp-rte');c.remove('-wp-print');c[c.index('-wp-fct')+1]=fn+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(d/'combined/report.json');c[c.index('-wp-session')+1]=str(d/'combined/session');c+=['-then','-report','-report-csv',str(d/'combined/properties.csv')];cmds.append(('combined',ev+['-then']+c))
 extra={src,eva_src,entry,unit,original,h,pathlib.Path(__file__),run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'}|set(view.glob('*.[ch]'));jobs.append((fn,d,cmds,extra))
def task(job):
 fn,d,cmds,extra=job;before=v.inputs(extra);v.write_json(d/'inputs-before.json',before);status={}
 try:
  for mode,a in cmds:
   try:v.command_run(a,d/mode)
   except (RuntimeError,subprocess.TimeoutExpired) as e:status[mode]=str(e)
   if (d/mode/'properties.csv').exists():
    rs=[x for x in csv.DictReader((d/mode/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];v.write_json(d/mode/'result.json',{'checks':rs});print(fn,mode,dict(collections.Counter(x['status'] for x in rs)),flush=True)
   if (d/mode/'report.json').exists():
    g=json.load((d/mode/'report.json').open());assert g;assert len({(x['goal'],x.get('behavior')) for x in g})==len(g);assert re.findall(r'\[wp\] (\d+) goals? scheduled',(d/mode/'command.log').read_text())==[str(len(g))];print(fn,mode,sum(x['passed'] for x in g),len(g),flush=True)
    for x in g:
     if not x['passed']:print(x['goal'],flush=True)
 finally:
  after=v.inputs(extra);v.write_json(d/'inputs-after.json',after);status['inputs_unchanged']=before==after;v.write_json(d/'status.json',status);assert before==after
with concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(task,jobs))
