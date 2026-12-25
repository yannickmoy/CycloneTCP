"""Source-linked scalar checks for label-index wrap; no huge string is allocated."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v,inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'dns__dns_common.c';native=profile/'native-command.txt';original=r/'dns/dns_common.c';s=original.read_text();f=next(x for x in inventory.definitions(s) if x['name']=='dnsEncodeName');body=s[f['body_start']:f['end']];assert 'uint_t i = 0;' in body and 'i++;' in body and 'dest[i + 1] = src[i];' in body;src=out/'control.c'
src.write_text(r'''
#include <stdint.h>
#include <stddef.h>
#include <assert.h>
#include <stdio.h>
_Static_assert(sizeof(size_t)==8 && sizeof(uint32_t)==4,"Reviewed scalar widths");
/*@ requires i==UINT32_MAX;
    requires remaining==(uint64_t)UINT32_MAX+1;
    terminates \true;exits \false;assigns \nothing;
*/
void proveDnsIndexWrap(uint32_t i,uint64_t remaining) {
 uint32_t offset=i+1;
 i++;
 /*@ assert offset_wrap: offset==0; */
 /*@ assert index_wrap: i==0; */
 /*@ assert next_index_within_long_label: i<remaining; */
 /*@ assert old_index_within_long_label: UINT32_MAX<remaining; */
 /*@ assert remaining_distance_increases: remaining-i>remaining-UINT32_MAX; */
}
int main(void) {
 uint32_t i=UINT32_MAX;uint64_t n=(uint64_t)UINT32_MAX+1;
 uint32_t offset=i+1;uint64_t old_distance=n-i;i++;
 assert(offset==0);assert(i==0);assert(i<n);assert((uint64_t)UINT32_MAX<n);assert(n-i>old_distance);
 proveDnsIndexWrap(UINT32_MAX,n);puts("five scalar wrap controls passed; no production call on a huge string");
}
''')
a=shlex.split((profile/'dnsEncodeName/command.txt').read_text());a=[x for x in a if not x.endswith('.c') or x.endswith('strategies.c')];a.insert(a.index('-then'),str(src));a[a.index('-wp-fct')+1]='proveDnsIndexWrap';a[a.index('-rte-initialized')+1]='proveDnsIndexWrap';a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');a[a.index('-wp-prover')+1]='qed,alt-ergo,z3,cvc5';a[a.index('-wp-script')+1]='init'
extra={src,original,native,profile/'config/net_config.h',profile/'dnsEncodeName/command.txt',run/'why3.conf',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 v.command_run(a,out);g=json.load((out/'report.json').open());assert g and all(x['passed'] for x in g)
 z=json.loads(subprocess.check_output(['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(out/'report.json'),str(out/'command.log'),'--functions','proveDnsIndexWrap','--allow-no-rte','proveDnsIndexWrap']))
 n=shlex.split(native.read_text());n.remove('-fsyntax-only');n[-1]=str(src);n+=['-O1','-fsanitize=undefined','-fno-sanitize-recover=all','-o',str(out/'control')];v.command_run(n,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'goals':g,'integrity':z,'native_scalar_checks':5,'production_body_sha256':v.digest(original),'scope':'Scalar recurrence in the nonseparator/non-NUL branch: both uint32_t i+1 and i++ wrap. No huge C object or production nontermination execution is claimed.'});print('Scalar wrap:',len(g),'WP goals and five native assertions passed.')
