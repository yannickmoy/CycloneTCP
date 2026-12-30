"""Source-linked unsigned-step checks; no huge DNS message is allocated or parsed."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--run',type=pathlib.Path,required=True);ap.add_argument('--out',type=pathlib.Path,required=True);args=ap.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir()
source=r/'dns/dns_common.c';header=r/'dns/dns_common.h';s=source.read_text();i=s.index('size_t dnsParseName(');j=s.index('int_t dnsCompareName(',i);body=s[i:j]
for pattern in ['n = src[pos++];','if((pos + n) > length)','pos += n;','while(pos >= sizeof(DnsHeader) && pos < length)']:assert pattern in body
assert re.search(r'#define\s+DNS_LABEL_MAX_SIZE\s+63',header.read_text())
c=out/'scalar.c';c.write_text(r'''#include <stddef.h>
#include <stdint.h>
#include <assert.h>
#include <stdio.h>
_Static_assert(sizeof(size_t)==8 && SIZE_MAX==UINT64_MAX,"Reviewed unsigned width");
/*@ requires pos%64==12;
    terminates \true; exits \false; assigns \nothing;
    ensures \result%64==12;
    ensures 12<=\result<SIZE_MAX;
*/
size_t proofDnsLabelStep(size_t pos) {
 size_t n=63;
 pos++;
 pos+=n;
 return pos;
}
/*@ terminates \true; exits \false; assigns \nothing;
    ensures \result==12;
*/
size_t proofDnsLabelWrap(void) {
 size_t pos=SIZE_MAX-51;
 pos++;
 pos+=63;
 return pos;
}
/*@ terminates \true; exits \false; assigns \nothing;
    ensures \result==0;
*/
int proofDnsWrappedLengthCheck(void) {
 size_t pos=SIZE_MAX-51;
 size_t length=SIZE_MAX,n=63;
 pos++;
 return pos+n>length;
}
int main(void) {
 const size_t values[]={12,76,SIZE_MAX-51,SIZE_MAX-115,SIZE_MAX-179};
 for(unsigned i=0;i<5;i++){size_t n=proofDnsLabelStep(values[i]);assert(n%64==12 && n>=12 && n<SIZE_MAX);}
 assert(proofDnsLabelWrap()==12 && proofDnsWrappedLengthCheck()==0);
 puts("Unsigned-step controls passed; no message storage allocated.");
}
''')
cmd=run/'dns__dns_common.c/dnsParseName/command.txt';native=run/'dns__dns_common.c/native-command.txt';extra={pathlib.Path(__file__).resolve(),source,header,c,cmd,native,run/'dns__dns_common.c/config/net_config.h'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(cmd.read_text());a[a.index('dns/dns_common.c')]=str(c);names=['proofDnsLabelStep','proofDnsLabelWrap','proofDnsWrappedLengthCheck']
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=','.join(names)
a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');a[a.index('-wp-prover')+1]='qed,alt-ergo,z3,cvc5';a[a.index('-wp-timeout')+1]='3';i=a.index('-wp-strategy');del a[i:i+2]
v.command_run(a,out)
g=json.load((out/'report.json').open());assert g and all(x['passed'] for x in g)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(c);a+=['-O1','-fsanitize=undefined','-fno-sanitize-recover=all','-o',str(out/'scalar')];v.command_run(a,out,'native-compile');v.command_run([str(out/'scalar')],out,'native-run')
after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
v.write_json(out/'source-link.json',{'source':str(source),'sha256':v.digest(source),'header_sha256':v.digest(header),'steps':['n = src[pos++];','if((pos + n) > length)','pos += n;'],'chosen_label':63,'chosen_length':'SIZE_MAX','chosen_position':'SIZE_MAX-51','resulting_position':12})
v.write_json(out/'result.json',{'inputs_unchanged':True,'goals':g,'native_scalar_calls':7,'huge_message_executed':False,'scope':'Checked scalar projections only. Does not construct a valid huge C allocation or certify whole-function nontermination. No scalar theorem imported as a production assumption.'});print(len(g),'scalar goals passed; no huge message executed.')
