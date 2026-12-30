"""Finite literal copy-definition comparisons with native memmove controls.

This checks both installed and candidate definitions without importing model
lemmas. Native overlap controls concern snapshot-copy semantics, not permission
for overlapping C structure assignments or memcpy calls.
"""
import argparse,hashlib,json,pathlib,re,subprocess,copy
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--theory',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--expect',choices=['match','discrepancy'],required=True);args=p.parse_args();theory=args.theory.resolve();out=args.out.resolve();out.mkdir();text=theory.read_text();start=text.index('  function memcpy\n');end=text.index('  predicate eqmem',start);definition=text[start:end];norm=lambda s:re.sub(r'\s+','',s);expr=norm(definition.split(': map int (block \'a) =',1)[1]);original='set mtgt ptgt.base (bwrite_seq (get msrc psrc.base) ptgt.offset (to_seq msrc[psrc.base] psrc.offset size))';candidate='set mtgt ptgt.base (bwrite_seq (get mtgt ptgt.base) ptgt.offset (to_seq msrc[psrc.base] psrc.offset (psrc.offset + size)))';assert expr in [norm(original),norm(candidate)],'Unrecognized copy expression';starts_from_source=expr==norm(original)
assert '= if e <= b then S.L.Nil else S.L.Cons (get a b) (to_seq a (b+1) e)' in text
assert '| S.L.Nil -> b' in text and '| S.L.Cons h tl -> M.(set (bwrite_seq b (o+1) tl) o h)' in text
(out/'copy-definition.txt').write_text(definition);src=out/'control.c';src.write_text('''#include <string.h>
#include <stdio.h>
int main(void) {
 for(unsigned sb=0;sb<2;sb++) for(unsigned n=0;n<=5;n++)
 for(unsigned so=0;so+n<=5;so++) for(unsigned to=0;to+n<=5;to++) {
  unsigned char blocks[3][5];
  for(unsigned b=0;b<3;b++) for(unsigned i=0;i<5;i++) blocks[b][i]=10*(b+1)+i;
  memmove(blocks[1]+to,blocks[sb]+so,n);
  printf("%u %u %u %u",sb,so,to,n);
  for(unsigned b=0;b<3;b++) for(unsigned i=0;i<5;i++) printf(" %u",(unsigned)blocks[b][i]);
  puts("");
 }
 return 0;
}
''');paths=[pathlib.Path(__file__).resolve(),theory,src];hashes=lambda:{str(x):hashlib.sha256(x.read_bytes()).hexdigest() for x in paths};before=hashes();cmd=['gcc','-std=c11','-O0','-Wall','-Wextra','-Werror','-fsanitize=undefined','-fno-sanitize-recover=all',str(src),'-o',str(out/'control')];subprocess.run(cmd,check=True,capture_output=True);native=subprocess.check_output([str(out/'control')],text=True);(out/'native-output.txt').write_text(native);cases=[]
for line in native.splitlines():
 values=list(map(int,line.split()));assert len(values)==19;sb,so,to,n=values[:4];old=[[10*(b+1)+i for i in range(5)] for b in range(3)];actual=[values[4+5*b:9+5*b] for b in range(3)];expected=copy.deepcopy(old);expected[1][to:to+n]=old[sb][so:so+n];assert expected==actual
 literal=copy.deepcopy(old);literal[1]=old[sb if starts_from_source else 1].copy();last=n if starts_from_source else so+n
 seq=old[sb][so:last] if last>so else []
 for i,value in enumerate(seq):literal[1][to+i]=value
 cases.append({'source_block':sb,'source_offset':so,'target_offset':to,'size':n,'literal':literal,'native':actual,'matches':literal==actual})
assert len(cases)==182;wrong=sum(not x['matches'] for x in cases);right=len(cases)-wrong
if args.expect=='match':assert wrong==0
else:assert wrong>0 and right>0
assert before==hashes();record={'scope':__doc__,'inputs_before':before,'inputs_after':hashes(),'inputs_unchanged':True,'native_command':cmd,'compiler':subprocess.check_output(['gcc','--version'],text=True).splitlines()[0],'literal_form':'installed' if starts_from_source else 'candidate','expected_outcome':args.expect,'case_count':len(cases),'matches':right,'mismatches':wrong,'cases':cases};(out/'result.json').write_text(json.dumps(record,indent=2)+'\n');print(record['literal_form'],len(cases),'controls:',right,'matches,',wrong,'mismatches')
