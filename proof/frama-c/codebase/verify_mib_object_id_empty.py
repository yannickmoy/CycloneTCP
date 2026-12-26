"""Prove explicit implied-empty object-ID branches on unchanged full production bodies."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'mibs__mib_common.c';overlay=out/'view/mibs';overlay.mkdir(parents=True);names=['mibEncodeObjectIdentifier','mibDecodeObjectIdentifier'];contracts={
'mibEncodeObjectIdentifier':r'''/*@
 requires implied != 0;
 requires objectIdLen==0;
 terminates \true;
 exits \false;
 assigns \result \from indirect:implied,indirect:objectIdLen;
 ensures \result==NO_ERROR;
*/
''',
'mibDecodeObjectIdentifier':r'''/*@
 requires implied != 0;
 requires oidLen==0;
 requires \valid(objectIdLen);
 requires \valid_read(pos);
 requires \initialized(pos) || pos==objectIdLen;
 terminates \true;
 exits \false;
 assigns \result,*objectIdLen;
 ensures \result==NO_ERROR;
 ensures *objectIdLen==0;
 ensures \initialized(objectIdLen);
*/
'''}
views=[]
for ext in ['c','h']:
 source=r/('mibs/mib_common.'+ext);original=source.read_text();s=original
 for fn in names:
  i=s.index('error_t '+fn+'(');a=s.rfind('/*@',0,i);s=s[:a]+contracts[fn]+s[i:]
 redirect='#include "'+str(overlay/'mib_common.h')+'"'
 if ext=='c':
  s=s.replace('#include "mibs/mib_common.h"',redirect);i=s.index('error_t mibDecodeObjectIdentifier(');a=s.index('   /*@\n      loop invariant',i);z=s.index('   for(i = 0; ; i++)',a);s=s[:a]+r'''   /*@ loop invariant i==0;
       loop invariant *pos>=0;
       loop invariant *objectIdLen==0;
       loop invariant \initialized(objectIdLen);
       loop assigns i;
       loop variant 1-i;
   */
'''+s[z:]
 assert v.verify.tokens(original)==v.verify.tokens(s.replace(redirect,'#include "mibs/mib_common.h"'));view=overlay/source.name;view.write_text(s);views.append(view)
sourcecmd=profile/'mibEncodeObjectIdentifier/command.txt';a=shlex.split(sourcecmd.read_text());a=[str(views[0]) if x=='mibs/mib_common.c' else x for x in a];a[a.index('-wp-fct')+1]=','.join(names);a[a.index('-rte-initialized')+1]=','.join(names);a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');i=a.index('-wp-strategy');del a[i:i+2];extra={pathlib.Path(__file__),sourcecmd,*views,run/'run-inputs.json',run/'why3.conf',profile/'config/net_config.h',profile/'native-command.txt'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 parse=a[:a.index('-then')]+['-print','-ocode',str(out/'parsed.c')];v.command_run(parse,out,'parse');s=(out/'parsed.c').read_text()
 for fn in names:
  i=s.rindex('error_t '+fn+'(');spec=s[s.rfind('/*@',0,i):i];assert 'implied ≢ 0' in spec and 'ensures' in spec
 v.command_run(a,out);g=json.load((out/'report.json').open());assert g;assert all(x['file']==str(views[0]) for x in g);integrity=json.loads(subprocess.check_output(['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(out/'report.json'),str(out/'command.log'),'--functions',*names]))
 native=shlex.split((profile/'native-command.txt').read_text());native.remove('-fsyntax-only');native[1:1]=['-E','-P'];one=subprocess.check_output(native,cwd=r);native[-1]=str(views[0]);two=subprocess.check_output(native,cwd=r);assert one==two;v.write_json(out/'native.json',{'preprocessing_identical':True,'command_view':native})
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
v.write_json(out/'result.json',{'goals':g,'integrity':integrity,'inputs_unchanged':True,'contracts':contracts,'scope':'Implied-empty encoder (all pointers unused) and decoder at oidLen0 (writable output length, readable cursor initialized already or by alias). Complete bodies retained. Decoder loop annotations specialize an unreachable body, preserving zero length through the loop. No nonempty or round-trip correctness claim.'});print(sum(x['passed'] for x in g),len(g),'implied empty object-ID goals')
