"""Check actual counter stores and preserve the unresolved INFO-trace profile."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v,inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();items=json.load((b/'ppp-restart-contexts.json').open());extra={pathlib.Path(__file__).resolve(),run/'why3.conf'};jobs=[]
for item in items:
 file,fn,field=item['file'],item['fn'],item['field'];profile=run/file.replace('/','__');d=out/fn;d.mkdir();src=profile/fn/'command.txt';native=profile/'native-command.txt';control=d/'control.c'
 control.write_text('''#include "FILE"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0,"Reviewed 32-bit unsigned counter");
_Static_assert(TRACE_LEVEL_INFO==4,"Reviewed INFO trace threshold");
#if PPP_TRACE_LEVEL >= 4
#error Ordinary control requires tracing below INFO
#endif
int main(void) {
 unsigned calls=0;
 const uint_t values[]={0,1,127,128,255,256,65535,65536,2147483647U,2147483648U,4294967294U,4294967295U};
 struct {uint32_t left;PppContext context;uint32_t right;} actual,expected;
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned k=0;k<12;k++) {
  memset(&actual,pattern,sizeof actual);memcpy(&expected,&actual,sizeof actual);
  expected.context.FIELD.restartCounter=values[k];
  FUNCTION(&actual.context,values[k]);calls++;
  assert(actual.context.FIELD.restartCounter==values[k]);
  assert(memcmp(&actual,&expected,sizeof actual)==0);
 }
 assert(calls==3072);printf("calls=%u; exact counter and complete object frame passed\\n",calls);
}
'''.replace('FILE',file).replace('FIELD',field).replace('FUNCTION',fn))
 extra|={src,native,control,profile/'config/net_config.h'};jobs.append((item,d,src,native,control))
before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);results=[]
for item,d,src,native,control in jobs:
 file,fn=item['file'],item['fn'];a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run')
 a=shlex.split(src.read_text());a=a[:a.index('-then')];i=next(i for i,x in enumerate(a) if x.startswith('-cpp-extra-args='));a[i]+=' -DPPP_TRACE_LEVEL=4';a+=['-print','-ocode',str(d/'trace-parsed.c')];v.command_run(a,d,'trace-parse');s=(d/'trace-parsed.c').read_text();f=next(x for x in inventory.definitions(s) if x['name']==fn);start=s.rfind('/*@',0,f['start']);spec=s[start:f['start']];body=s[f['body_start']:f['end']];assert 'terminates \\false;' in spec and 'exits \\true;' in spec and 'requires' not in spec and 'assigns' not in spec;assert 'fprintf(' in body and 'osSuspendAllTasks(' in body and 'osResumeAllTasks(' in body
 n=shlex.split(native.read_text());n.insert(1,'-DPPP_TRACE_LEVEL=4');v.command_run(n,d,'trace-native');n.remove('-fsyntax-only');n[1:1]=['-E','-P'];one=subprocess.check_output(n,cwd=r);n[-1]=str(b/'out-ppp-restart-next/before'/file);two=subprocess.check_output(n,cwd=r);assert one==two
 results.append({'function':fn,'ordinary_calls':3072,'whole_object_frame':True,'trace_calls_present':True,'trace_unresolved_contract_selected':True,'trace_native_preprocessing_identical':True})
after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'functions':results,'scope':'Actual-body ordinary scalar stores under UBSan. INFO tracing parse/native validation only; logging effects not certified.'});assert before==after;print('9216 actual counter stores passed; all three INFO tracing fallbacks preserved.')
