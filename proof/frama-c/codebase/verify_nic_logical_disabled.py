"""Supplementary VLAN-disabled identity branch; never a proof of enabled traversal."""
import argparse,pathlib,json,shlex,sys,csv,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='nicGetLogicalInterface';profile=run/'core__nic.c';d=profile/fn;config=out/'config';config.mkdir();cfg=config/'net_config.h';cfg.write_text('#include "'+str(profile/'config/net_config.h')+'"\n#undef ETH_VLAN_SUPPORT\n#define ETH_VLAN_SUPPORT DISABLED\n');old=str(profile/'config');new=str(config)
caller=out/'entry.c';caller.write_text(r'''#include "core/nic.c"
void proofEvaGeneratedEntry(void) {
 NetInterface unwritten;static const NetInterface readonly={0};
 NetInterface *result=nicGetLogicalInterface(NULL);
 /*@ assert null: result==\null; */
 result=nicGetLogicalInterface(&unwritten);
 /*@ assert unwritten: result==&unwritten; */
 result=nicGetLogicalInterface(&unwritten+1);
 /*@ assert one_past: result==&unwritten+1; */
 result=nicGetLogicalInterface((NetInterface *)&readonly);
 /*@ assert readonly: result==&readonly; */
}
''')
control=out/'control.c';control.write_text(r'''#include "core/nic.c"
#include <assert.h>
#include <stdio.h>
#include <string.h>
#if ETH_VLAN_SUPPORT != DISABLED
#error Supplementary disabled profile only
#endif
int main(void){
 NetInterface node,unwritten;static const NetInterface readonly={0};unsigned calls=0;
 for(unsigned seed=0;seed<256;seed++){
  memset(&node,seed,sizeof node);unsigned char before[sizeof node];memcpy(before,&node,sizeof node);
  NetInterface *choices[]={NULL,&node,&node+1,(NetInterface *)&readonly,&unwritten};
  for(unsigned i=0;i<5;i++){assert(nicGetLogicalInterface(choices[i])==choices[i]);calls++;assert(memcmp(before,&node,sizeof node)==0);}
 }
 assert(calls==1280);printf("actual_calls=%u; supplementary disabled identity branch passed\n",calls);
}
''')
wp=d/'command.txt';ev=d/'eva'/fn/'command.txt';native=profile/'native-command.txt';extra={cfg,caller,control,wp,ev,native,run/'why3.conf',run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve()}|set((d/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 a=[x.replace(old,new) for x in shlex.split(wp.read_text())];a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');v.command_run(a,out,'proof');g=json.load((out/'report.json').open());assert g and all(x['passed'] for x in g);integrity=json.loads(subprocess.check_output(['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(out/'report.json'),str(out/'proof.log'),'--functions',fn,'--allow-no-rte',fn]));
 a=[str(caller) if x.endswith('/entry.c') else x.replace(old,new) for x in shlex.split(ev.read_text())];a[a.index('-save')+1]=str(out/'eva.sav');a[a.index('-report-csv')+1]=str(out/'properties.csv');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];v.command_run(a,out,'eva');checks=[x for x in csv.DictReader((out/'properties.csv').open(),delimiter='\t') if x['function'] in [fn,'proofEvaGeneratedEntry']];assert checks and all(x['status']=='Valid' for x in checks)
 a=[x.replace(old,new) for x in shlex.split(native.read_text())];a.remove('-fsyntax-only');a[-1]=str(control);a += ['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'native');assert 'actual_calls=1280;' in (out/'native.log').read_text()
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;v.write_json(out/'result.json',{'goals':g,'integrity':integrity,'checks':checks,'native_calls':1280,'inputs_unchanged':True,'scope':'Supplementary VLAN-disabled branch only. Pure return of input pointer, no direct RTE-generating operation; NULL, unwritten, one-past and read-only pointers. Enabled traversal remains a separate unresolved proof.'});print(len(g),'independent goals;',len(checks),'Valid properties; native 1280')
