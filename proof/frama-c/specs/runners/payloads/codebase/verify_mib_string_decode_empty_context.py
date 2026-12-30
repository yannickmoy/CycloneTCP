"""Check empty implied callers: signed nonzero modes split by sign; full cursor at zero bound and full bound at SIZE_MAX cursor. Complete actual bodies and caller WP; no universal relational-heap claim."""
import argparse,pathlib,json,sys,shlex,csv,collections
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();src=run/'command.json';view=run/'view/mibs/mib_common.c';entry=out/'entry.c';text='#include "'+str(view)+'"\n#include <__fc_builtin.h>\n#include <stdint.h>\nvoid proofEvaGeneratedEntry(void) {\n'
for sign,lo,hi in [('positive',1,2147483647),('negative',-2147483648,-1)]:
 for edge in ['zero_bound','max_cursor']:
  suffix=sign+'_'+edge
  pos='(size_t)Frama_C_unsigned_long_long_interval(0,UINT64_MAX)' if edge=='zero_bound' else 'SIZE_MAX'
  bound='0' if edge=='zero_bound' else '(size_t)Frama_C_unsigned_long_long_interval(0,UINT64_MAX)'
  text+=f''' {{ size_t pos={pos},bound={bound},old=pos,cap=(size_t)Frama_C_unsigned_long_long_interval(0,UINT64_MAX);int mode=Frama_C_interval({lo},{hi});
 size_t len;error_t e=mibDecodeOctetString(NULL,bound,&pos,NULL,cap,&len,mode);
 /*@ assert octet_{suffix}: e==NO_ERROR && len==0 && pos==old; */
 char_t string[1];e=mibDecodeString(NULL,bound,&pos,string,cap,mode);
 /*@ assert string_{suffix}: e==NO_ERROR && string[0]==0 && pos==old; */
 e=mibDecodeOctetString(NULL,bound,&pos,NULL,cap,&pos,mode);
 /*@ assert length_alias_{suffix}: e==NO_ERROR && pos==0; */
 pos=old;e=mibDecodeString(NULL,bound,&pos,(char_t *)&pos,cap,mode);
 /*@ assert byte_alias_{suffix}: e==NO_ERROR && ((char_t *)&pos)[0]==0; */
 }}\n'''
text+=''' { static const size_t readonly=SIZE_MAX;size_t len;char_t string[1];error_t e=mibDecodeOctetString(NULL,SIZE_MAX,(size_t *)&readonly,NULL,SIZE_MAX,&len,-1);
 /*@ assert readonly_octet: e==NO_ERROR && len==0 && readonly==SIZE_MAX; */
 e=mibDecodeString(NULL,SIZE_MAX,(size_t *)&readonly,string,SIZE_MAX,-1);
 /*@ assert readonly_string: e==NO_ERROR && string[0]==0 && readonly==SIZE_MAX; */
 }
}
''';entry.write_text(text)

a=json.load(src.open());a=a[:a.index('-then')];a=[str(entry) if x==str(view) else x for x in a];fns='mibDecodeOctetString,mibDecodeString';a+=['-main','proofEvaGeneratedEntry','-no-lib-entry','-then','-warn-invalid-pointer','-rte','-rte-select',fns,'-rte-initialized',fns,'-then','-no-rte','-deps','-show-indirect-deps','-from-verify-assigns','-eva','-eva-precision','4','-eva-no-skip-stdlib-specs','-eva-no-remove-redundant-alarms','-then','-report','-report-csv',str(out/'properties.csv'),'-save',str(out/'eva.sav')]
c=json.load(src.open());c=['-no-eva']+c[c.index('-wp'):];c.remove('-wp-rte');c[c.index('-wp-fct')+1]=fns+',proofEvaGeneratedEntry';c[c.index('-wp-report-json')+1]=str(out/'report.json');c[c.index('-wp-session')+1]=str(out/'session');c+=['-then','-report','-report-csv',str(out/'properties.csv')];a[a.index('-report-csv')+1]=str(out/'eva-properties.csv');a+=['-then']+c

extra={src,view,view.with_suffix('.h'),entry,run/'inputs-before.json',pathlib.Path(__file__)};extra.update(pathlib.Path(k) for k in json.load((run/'inputs-before.json').open()) if pathlib.Path(k).suffix in ['.conf','.h']);before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:v.command_run(a,out)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
rs=[x for x in csv.DictReader((out/'properties.csv').open(),delimiter='\t') if x['function'] in [*fns.split(','),'proofEvaGeneratedEntry']];v.write_json(out/'result.json',{'checks':rs,'inputs_unchanged':True,'goals':json.load((out/'report.json').open())});print(dict(collections.Counter((x['function'],x['status']) for x in rs)),flush=True)
assert all(x['status'] in ['Valid','Dead'] for x in rs)
