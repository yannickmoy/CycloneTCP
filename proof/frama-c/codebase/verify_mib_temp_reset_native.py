"""Check actual temporary-record resets against complete global-object byte frames."""
import argparse,json,pathlib,re,shlex,sys
r=pathlib.Path.cwd(); b=r/'proof/frama-c/codebase'; sys.path.insert(0,str(b)); import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();work=args.out.resolve();work.mkdir();results=[]
for stem,prefix,typ,base,fields,feature in [
 ('snmp_usm_mib','snmpUsmMib','SnmpUsmMibBase','snmpUsmMibBase',['tempUser'],'SNMP_USM_MIB_SUPPORT'),
 ('snmp_community_mib','snmpCommunityMib','SnmpCommunityMibBase','snmpCommunityMibBase',['tempCommunity'],'SNMP_COMMUNITY_MIB_SUPPORT'),
 ('snmp_vacm_mib','snmpVacmMib','SnmpVacmMibBase','snmpVacmMibBase',['tempGroupEntry','tempAccessEntry','tempViewEntry'],'SNMP_VACM_MIB_SUPPORT')]:
 out=work/stem;out.mkdir();profile=run/('mibs__'+stem+'_impl.c');native=profile/'native-command.txt';module=r/('mibs/'+stem+'_module.c');control=out/'control.c';fixture=out/'base-object.c'
 declarations=re.findall(r'^'+typ+' '+base+r';\s*$',module.read_text(),re.M);assert len(declarations)==1
 fixture.write_text('#include "core/net.h"\n#include "mibs/'+stem+'_module.h"\n#if '+feature+' != ENABLED\n#error Selected MIB must be enabled\n#endif\n'+declarations[0].strip()+'\n')
 v.write_json(out/'base-object.json',{'source':str(module),'source_sha256':v.digest(module),'exact_declaration':declarations[0].strip(),'fixture_sha256':v.digest(fixture),'scope':'Exact source-extracted base object; unrelated callback descriptor constants excluded to permit linking under default ASan global instrumentation. No function body replaced.'})
 zero='\n'.join('  memset(expected+offsetof('+typ+','+f+'),0,sizeof('+base+'.'+f+'));' for f in fields)
 control.write_text('#include "mibs/'+stem+'_impl.c"\n#include <assert.h>\n#include <stddef.h>\n#include <stdio.h>\n#include <string.h>\n'+f'''int main(void) {{
 unsigned calls=0; SnmpAgentContext contexts[2];
 unsigned char expected[sizeof({base})];
 for(unsigned operation=0;operation<2;operation++) {{
  memset(expected,0,sizeof expected);
  if(operation) {prefix}Unlock(); else {prefix}Lock(); calls++;
  assert(memcmp(expected,&{base},sizeof expected)==0);
 }}
 for(unsigned seed=0;seed<256;seed++)for(unsigned mode=0;mode<2;mode++)for(unsigned ctx=0;ctx<3;ctx++)for(unsigned operation=0;operation<2;operation++) {{
  unsigned char *bytes=(unsigned char *)&{base};
  for(size_t j=0;j<sizeof({base});j++)bytes[j]=(unsigned char)(mode?seed+37*j:seed);
  {base}.context=ctx?&contexts[ctx-1]:NULL;
  memcpy(expected,&{base},sizeof expected);
{zero}
  for(unsigned repeat=0;repeat<2;repeat++) {{
   if(operation) {prefix}Unlock(); else {prefix}Lock(); calls++;
   assert(memcmp(expected,&{base},sizeof expected)==0);
   assert({base}.context==(ctx?&contexts[ctx-1]:NULL));
  }}
 }}
 assert(calls==6146);printf("actual_calls=%u; base_bytes=%zu; exact byte frames and zeroed fields passed\\n",calls,sizeof({base}));
}}
''')
 extra={native,module,fixture,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a += [str(fixture),'-O1','-g','-fno-builtin-memset','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
 try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
 finally:
  after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(out/'run.log').read_text();assert 'actual_calls=6146;' in text
 result={'functions':[prefix+'Lock',prefix+'Unlock'],'actual_calls':6146,'inputs_unchanged':True,'scope':'Actual function bodies; full global byte frames, all 256 constant/patterned seeds, NULL/two non-NULL context pointers, both functions and repeated calls; initial global zero state. Actual base-object declaration extracted from source, default ASan globals retained. ASan/UBSan; no secure-erasure or synchronization claim.'};v.write_json(out/'result.json',result);results.append(result);print(stem,text,flush=True)
v.write_json(work/'results.json',results)
