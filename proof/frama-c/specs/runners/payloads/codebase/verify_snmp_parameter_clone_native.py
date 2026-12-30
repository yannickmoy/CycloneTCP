"""Check production field copying and frames with disjoint, identical and overlapping entries."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'snmp__snmp_agent_usm.c';native=profile/'native-command.txt';control=out/'control.c';t=json.load((b/'snmp-parameter-clone-contexts.json').open())[0];fields=t['fields'];reference=''.join(f' memmove(&dest->{k},&source->{k},sizeof dest->{k});\n' for k in fields);init=''.join(f' memset(&source.{k},0xA5,sizeof source.{k});\n' for k in fields);check=''.join(f' assert(memcmp(&dest.{k},&source.{k},sizeof dest.{k})==0);\n' for k in fields)
control.write_text(r'''#include "snmp/snmp_agent_usm.c"
#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>
_Static_assert(SNMP_AGENT_SUPPORT==ENABLED && SNMP_V3_SUPPORT==ENABLED && SNMP_MAX_KEY_SIZE==64 && sizeof(SnmpKey)==64,"Reviewed active key-storage layout");
_Static_assert(sizeof(SnmpAccess)==4 && (SnmpAccess)-1>0 && sizeof(SnmpAuthProtocol)==4 && (SnmpAuthProtocol)-1>0 && sizeof(SnmpPrivProtocol)==4 && (SnmpPrivProtocol)-1>0,"Reviewed unsigned enum representations");
typedef union {SnmpUserEntry first;struct {uint8_t pad[64];SnmpUserEntry second;} d64;struct {uint8_t pad[128];SnmpUserEntry second;} d128;struct {uint8_t pad[256];SnmpUserEntry second;} d256;} Mixed;
_Static_assert(offsetof(Mixed,d64.second)==64 && offsetof(Mixed,d128.second)==128 && offsetof(Mixed,d256.second)==256,"Aligned whole-object overlap offsets");
static void reference(SnmpUserEntry *dest,const SnmpUserEntry *source){
'''+reference+r'''}
int main(void){
 unsigned long ordinary=0,overlap=0,fresh=0;SnmpUserEntry objects[3],expected[3];
 for(unsigned seed=0;seed<256;seed++)for(unsigned src=0;src<3;src++)for(unsigned dst=0;dst<3;dst++)for(unsigned mode=0;mode<2;mode++){
  unsigned char *p=(unsigned char *)objects;for(size_t i=0;i<sizeof objects;i++)p[i]=(unsigned char)(mode?seed+37*i:seed);memcpy(expected,objects,sizeof objects);
  for(unsigned repeat=0;repeat<2;repeat++){reference(&expected[dst],&expected[src]);snmpCloneSecurityParameters(&objects[dst],&objects[src]);ordinary++;assert(memcmp(objects,expected,sizeof objects)==0);}
 }
 for(unsigned seed=0;seed<256;seed++)for(unsigned layout=0;layout<3;layout++)for(unsigned reverse=0;reverse<2;reverse++)for(unsigned mode=0;mode<2;mode++){
  Mixed actual,want;unsigned char *p=(unsigned char *)&actual;for(size_t i=0;i<sizeof actual;i++)p[i]=(unsigned char)(mode?seed+37*i:seed);memcpy(&want,&actual,sizeof actual);
  SnmpUserEntry *a=layout==0?&actual.d64.second:layout==1?&actual.d128.second:&actual.d256.second,*e=layout==0?&want.d64.second:layout==1?&want.d128.second:&want.d256.second;
  SnmpUserEntry *dst=reverse?&actual.first:a,*src=reverse?a:&actual.first,*edst=reverse?&want.first:e,*esrc=reverse?e:&want.first;
  for(unsigned repeat=0;repeat<2;repeat++){reference(edst,esrc);snmpCloneSecurityParameters(dst,src);overlap++;assert(memcmp(&actual,&want,sizeof actual)==0);}
 }
 {SnmpUserEntry source,dest;
'''+init+r''' snmpCloneSecurityParameters(&dest,&source);fresh++;
'''+check+r''' snmpCloneSecurityParameters(&dest,&dest);fresh++;
'''+check+r''' }
 assert(ordinary==9216 && overlap==6144 && fresh==2);printf("ordinary=%lu; overlap=%lu; fresh=%lu; actual_calls=%lu; seven field copies and complete frames passed
",ordinary,overlap,fresh,ordinary+overlap+fresh);
}
'''.replace('passed\n"','passed\\n"'))
# Keep the C format string escaped without changing other literal text.
s=control.read_text();s=s.replace('passed\n"','passed\\n"');control.write_text(s)
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'ordinary=(\d+); overlap=(\d+); fresh=(\d+); actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'actual_calls':int(m[4]),'ordinary':int(m[1]),'native_overlap_controls':int(m[2]),'fresh_controls':int(m[3]),'scope':'Actual source body with opaque synthetic byte patterns. All256 seeds, constant/patterned modes, every source/destination pair in three-entry array, repeated calls; aligned64/128/256-byte whole-object overlaps in both directions. Each corresponding64-byte key copy remains disjoint or identical. Sequential field-offset memmove reference preserves alias effects and complete untouched bytes. Fresh destination and self-copy with only source fields initialized. Native union controls do not certify a formal alias model.'});print(text)
