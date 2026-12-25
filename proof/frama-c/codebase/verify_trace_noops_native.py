"""Exercise actual low-trace bodies and verify that logging-enabled branches remain present and unresolved."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v,inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for item in json.load((b/'trace-noops-contexts.json').open()):
 file,fn=item['file'],item['fn'];work=out/fn;work.mkdir();profile=run/file.replace('/','__');native=profile/'native-command.txt';command=profile/fn/'command.txt';control=work/'control.c';head='#include "'+file+'"\n#include <assert.h>\n#include <stdint.h>\n#include <stdio.h>\n#include <string.h>\n#if '+item['trace']+'>='+str(item['threshold'])+'\n#error Requires ordinary low-trace profile\n#endif\n_Static_assert(sizeof(size_t)==8 && TRACE_LEVEL_ERROR==2 && TRACE_LEVEL_DEBUG==5,"Reviewed trace thresholds and size_t");\n'
 if item['void']:
  body=r'''int main(void){
 LldpAgentContext contexts[3],expected[3];unsigned long calls=0;
 for(unsigned seed=0;seed<256;seed++)for(unsigned slot=0;slot<3;slot++){
  memset(contexts,seed,sizeof contexts);memcpy(expected,contexts,sizeof contexts);
  for(unsigned repetition=0;repetition<2;repetition++){FN(&contexts[slot]);calls++;assert(memcmp(contexts,expected,sizeof contexts)==0);}
 }
 LldpAgentContext unwritten;FN(&unwritten);calls++;FN(NULL);calls++;FN(&unwritten+1);calls++;
 const LldpAgentContext readonly;FN((LldpAgentContext *)&readonly);calls++;
 assert(calls==1540UL);printf("actual_calls=%lu; unchanged complete objects, NULL, fresh, one-past, readonly unwritten objects\n",calls);
}
''';expected=1540
 else:
  body=r'''int main(void){
 uint8_t bytes[48],old[48];unsigned long calls=0;const unsigned offsets[]={0,1,47};
 const size_t lengths[]={0,1,2,7,16,UINT32_MAX,(size_t)UINT32_MAX+1,SIZE_MAX};
 for(unsigned seed=0;seed<256;seed++)for(unsigned k=0;k<3;k++)for(unsigned j=0;j<8;j++){
  memset(bytes,seed,sizeof bytes);memcpy(old,bytes,sizeof bytes);
  assert(FN(bytes+offsets[k],lengths[j])==NO_ERROR && memcmp(bytes,old,sizeof bytes)==0);calls++;
 }
 uint8_t fresh[1];assert(FN(fresh,SIZE_MAX)==NO_ERROR);calls++;
 assert(FN(NULL,SIZE_MAX)==NO_ERROR);calls++;assert(FN(bytes+48,SIZE_MAX)==NO_ERROR);calls++;
 const uint8_t readonly[1];assert(FN(readonly,SIZE_MAX)==NO_ERROR);calls++;
 assert(calls==6148UL);printf("actual_calls=%lu; constant success, full byte frames, full-range length boundaries, NULL, fresh, one-past and readonly unwritten input\n",calls);
}
''';expected=6148
 trace_config=work/'trace-config';trace_config.mkdir();trace_header=trace_config/'net_config.h';trace_header.write_text('#include \"'+str(profile/'config/net_config.h')+'\"\n#undef '+item['trace']+'\n#define '+item['trace']+' '+str(item['threshold'])+'\n');control.write_text(head+body.replace('FN',fn));extra={trace_header,native,command,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf',run/'run-inputs.json'}|set((profile/fn/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(work/'inputs-before.json',before)
 try:
  a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(work/'control')];v.command_run(a,work,'compile');v.command_run([str(work/'control')],work,'run')
  a=shlex.split(command.read_text());a=a[:a.index('-then')];a+=['-print','-ocode',str(work/'ordinary-parsed.c')];v.command_run(a,work,'ordinary-parse');text=(work/'ordinary-parsed.c').read_text();f=next(x for x in inventory.definitions(text) if x['name']==fn);body=text[f['body_start']:f['end']];code=v.verify.tokens('{'+body)
  allowed=['{}','{return;}'] if item['void'] else ['{return NO_ERROR;}','{return 0;}','{return (error_t)0;}','{return (error_t)NO_ERROR;}','{error_t __retres;__retres=NO_ERROR;return __retres;}'];assert code in [v.verify.tokens(x) for x in allowed],body
  a=shlex.split(command.read_text());a=a[:a.index('-then')];i=next(i for i,x in enumerate(a) if x.startswith('-cpp-extra-args='));a[i]=a[i].replace(str(profile/'config'),str(trace_config));a+=['-print','-ocode',str(work/'trace-parsed.c')];v.command_run(a,work,'trace-parse');s=(work/'trace-parsed.c').read_text();f=next(x for x in inventory.definitions(s) if x['name']==fn);start=s.rfind('/*@',0,f['start']);spec=s[start:f['start']];body=s[f['body_start']:f['end']];assert 'terminates \\false;' in spec and 'exits \\true;' in spec and 'requires' not in spec and 'assigns' not in spec and 'ensures' not in spec;assert 'fprintf(' in body and 'osSuspendAllTasks(' in body and 'osResumeAllTasks(' in body
  if fn in ['mqttSnDumpWillMsg','mqttSnDumpWillMsgUpd']:assert 'debugDisplayArray' in body
  a=[x.replace(str(profile/'config'),str(trace_config)) for x in shlex.split(native.read_text())];v.command_run(a,work,'trace-native');a.remove('-fsyntax-only');a[1:1]=['-E','-P'];one=subprocess.check_output(a,cwd=r);a[-1]=str(b/'out-trace-noops-next/before'/file);two=subprocess.check_output(a,cwd=r);assert one==two
 finally:
  after=v.inputs(extra);v.write_json(work/'inputs-after.json',after);v.write_json(work/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(work/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==expected
 result={'function':fn,'actual_calls':expected,'inputs_unchanged':True,'trace_native_preprocessing_identical':True,'trace_unresolved_contract_selected':True,'trace_calls_retained':True,'no_rte_exception':'Parsed actual body has only return or constant return; no memory/arithmetic/call operation to instrument.','ordinary_body_tokens':code,'trace_threshold':{item['trace']:item['threshold']},'scope':'Actual source, ASan/UBSan including default global instrumentation, patterned complete frames and NULL/fresh/one-past/readonly arguments. Trace-enabled branch parsed and native preprocessed, not executed or proved.'};v.write_json(work/'result.json',result);results.append(result);print(fn,text,flush=True)
v.write_json(out/'result.json',{'actual_calls':sum(x['actual_calls'] for x in results),'functions':results})
