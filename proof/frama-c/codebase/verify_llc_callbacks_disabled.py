"""Verify the disabled LLC fallback separately from enabled registration bodies."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__ethernet.c';source=profile/'ethAttachLlcRxCallback/command.txt';config=out/'config';config.mkdir();text=(profile/'config/net_config.h').read_text();(config/'net_config.h').write_text(text+'\n#undef ETH_LLC_SUPPORT\n#define ETH_LLC_SUPPORT DISABLED\n');a=shlex.split(source.read_text());i=next(i for i,x in enumerate(a) if x.startswith('-cpp-extra-args='));a[i]+=' -iquote '+str(config)
for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]='ethAttachLlcRxCallback,ethDetachLlcRxCallback'
a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');control=out/'control.c';control.write_text(r'''#include "core/ethernet.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if ETH_LLC_SUPPORT != DISABLED
#error Disabled fallback profile required
#endif
static void callback(NetInterface *interface,EthHeader *header,const uint8_t *data,
 size_t length,NetRxAncillary *ancillary,void *param) {
 (void)interface;(void)header;(void)data;(void)length;(void)ancillary;(void)param;assert(0);
}
int main(void) {
 NetInterface interface,snapshot;char opaque;unsigned calls=0;
 for(unsigned k=0;k<16;k++) {
  memset(&interface,k*17,sizeof interface);memcpy(&snapshot,&interface,sizeof interface);
  assert(ethAttachLlcRxCallback(NULL,callback,&opaque+1)==ERROR_NOT_IMPLEMENTED);calls++;
  assert(ethAttachLlcRxCallback(&interface+1,callback,&opaque+1)==ERROR_NOT_IMPLEMENTED);calls++;
  assert(ethAttachLlcRxCallback(&interface,NULL,NULL)==ERROR_NOT_IMPLEMENTED);calls++;
  assert(ethDetachLlcRxCallback(NULL)==ERROR_NOT_IMPLEMENTED);calls++;
  assert(ethDetachLlcRxCallback(&interface+1)==ERROR_NOT_IMPLEMENTED);calls++;
  assert(ethDetachLlcRxCallback(&interface)==ERROR_NOT_IMPLEMENTED);calls++;
  assert(memcmp(&interface,&snapshot,sizeof interface)==0);
 }
 assert(calls==96);puts("96 disabled LLC fallback calls passed; no object change or callback invocation");
}
''');extra={pathlib.Path(__file__).resolve(),source,control,config/'net_config.h',profile/'config/net_config.h',profile/'native-command.txt',run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:
 v.command_run(a,out,'independent');n=shlex.split((profile/'native-command.txt').read_text());n[1:1]=['-iquote',str(config)];n.remove('-fsyntax-only');n[-1]=str(control);n+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(n,out,'compile');v.command_run([str(out/'control')],out,'run')
 n=shlex.split((profile/'native-command.txt').read_text());n[1:1]=['-iquote',str(config),'-E','-P'];n.remove('-fsyntax-only');one=subprocess.check_output(n,cwd=r);n[-1]=str(b/'out-llc-callbacks-next/before/core/ethernet.c');two=subprocess.check_output(n,cwd=r);assert one==two
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
q=json.load((out/'report.json').open());assert q and all(x['passed'] for x in q);check=json.loads(subprocess.check_output(['python3','/home/moy/framac_by_llm_project/LEANin/scripts/check_wp.py',str(out/'report.json'),str(out/'independent.log'),'--functions','ethAttachLlcRxCallback','ethDetachLlcRxCallback','--allow-no-rte','ethAttachLlcRxCallback','ethDetachLlcRxCallback']))
v.write_json(out/'result.json',{'inputs_unchanged':True,'goals':q,'integrity':check,'actual_native_calls':96,'preprocessing_identical':True,'scope':'Feature-disabled constant-return branch, no preconditions or writes. Reviewed no-direct-RTE exception for both stubs; not additional production successes.'});print('Disabled LLC fallback:',len(q),'goals and 96 native calls passed.')
