"""Exercise actual PPP empty trace callbacks and retain the logging-enabled branch."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v,inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for item in json.load((b/'lcp-ignored-packets-contexts.json').open()):
 file,fn=[item[x] for x in ['file','fn']];work=out/fn;work.mkdir();profile=run/file.replace('/','__');native=profile/'native-command.txt';command=profile/fn/'command.txt';control=work/'control.c'
 control.write_text(r'''#include "FILE"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#if PPP_TRACE_LEVEL >= 4
#error Requires ordinary below-INFO tracing
#endif
_Static_assert(PPP_SUPPORT==ENABLED && sizeof(uint_t)==4 && TRACE_LEVEL_INFO==4 && NO_ERROR==0,"Reviewed PPP profile and INFO threshold");
int main(void){
 PppContext contexts[3],expected[3];PACKET packets[3],saved[3];unsigned long calls=0;
 for(unsigned seed=0;seed<256;seed++)for(unsigned slot=0;slot<3;slot++)for(unsigned pslot=0;pslot<3;pslot++){
  memset(contexts,seed,sizeof contexts);memcpy(expected,contexts,sizeof contexts);
  memset(packets,255-seed,sizeof packets);memcpy(saved,packets,sizeof packets);
  for(unsigned mode=0;mode<4;mode++){
   PppContext *context=mode==1?NULL:&contexts[slot];
   const PACKET *packet=mode==2?NULL:mode==3?(const PACKET*)&contexts[slot]:&packets[pslot];
   assert(FN(context,packet)==NO_ERROR);calls++;
   assert(memcmp(contexts,expected,sizeof contexts)==0);assert(memcmp(packets,saved,sizeof packets)==0);
  }
 }
 PppContext unwritten;PACKET packet;
 assert(FN(&unwritten,&packet)==NO_ERROR);calls++;
 assert(FN(NULL,NULL)==NO_ERROR);calls++;assert(FN(&unwritten+1,&packet+1)==NO_ERROR);calls++;
 static const PppContext readonly={.timeout=37};static const PACKET readonlyPacket={.identifier=73};
 assert(FN((PppContext *)&readonly,&readonlyPacket)==NO_ERROR);calls++;assert(readonly.timeout==37 && readonlyPacket.identifier==73);
 assert(calls==9220UL);printf("actual_calls=%lu; constant success, full context/packet frames, NULL, alias, unwritten, one-past and read-only controls passed\n",calls);
}
'''.replace('FILE',file).replace('FN',fn).replace('PACKET',item['packet']))
 extra={native,command,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf'}|set((profile/fn/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(work/'inputs-before.json',before)
 try:
  a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','--param=asan-globals=0','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(work/'control')];v.command_run(a,work,'compile');v.command_run([str(work/'control')],work,'run')
  a=shlex.split(command.read_text());a=a[:a.index('-then')];a+=['-print','-ocode',str(work/'ordinary-parsed.c')];v.command_run(a,work,'ordinary-parse');text=(work/'ordinary-parsed.c').read_text();f=next(x for x in inventory.definitions(text) if x['name']==fn);body=text[f['body_start']:f['end']];assert v.verify.tokens('{'+body) in [v.verify.tokens('{return 0;}'),v.verify.tokens('{return NO_ERROR;}'),v.verify.tokens('{return (error_t)0;}'),v.verify.tokens('{error_t __retres; __retres=NO_ERROR; return __retres;}')],body
  a=shlex.split(command.read_text());a=a[:a.index('-then')];i=next(i for i,x in enumerate(a) if x.startswith('-cpp-extra-args='));a[i]+=' -DPPP_TRACE_LEVEL=4';a+=['-print','-ocode',str(work/'trace-parsed.c')];v.command_run(a,work,'trace-parse');s=(work/'trace-parsed.c').read_text();f=next(x for x in inventory.definitions(s) if x['name']==fn);start=s.rfind('/*@',0,f['start']);spec=s[start:f['start']];body=s[f['body_start']:f['end']];assert 'terminates \\false;' in spec and 'exits \\true;' in spec and 'requires' not in spec and 'assigns' not in spec;assert 'fprintf(' in body and 'osSuspendAllTasks(' in body and 'osResumeAllTasks(' in body
  a=shlex.split(native.read_text());a.insert(1,'-DPPP_TRACE_LEVEL=4');v.command_run(a,work,'trace-native');a.remove('-fsyntax-only');a[1:1]=['-E','-P'];one=subprocess.check_output(a,cwd=r);a[-1]=str(b/'out-lcp-ignored-packets-next/before'/file);two=subprocess.check_output(a,cwd=r);assert one==two
 finally:
  after=v.inputs(extra);v.write_json(work/'inputs-after.json',after);v.write_json(work/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(work/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==9220
 result={'function':fn,'actual_calls':int(m[1]),'inputs_unchanged':True,'trace_native_preprocessing_identical':True,'trace_unresolved_contract_selected':True,'trace_calls_retained':True,'scope':'256 full byte patterns, three context and three packet positions, four pointer modes. Constant status and both whole-array frames per call; NULL, alias, unwritten, one-past and read-only controls. ASan/UBSan with global instrumentation disabled to permit linker garbage collection of unrelated callback tables; this does not instrument global redzones. INFO tracing parse/native preprocessing and open contract checked separately; logging effects not certified.'};v.write_json(work/'result.json',result);results.append(result);print(fn,text,flush=True)
v.write_json(out/'result.json',{'actual_calls':sum(x['actual_calls'] for x in results),'functions':results})
