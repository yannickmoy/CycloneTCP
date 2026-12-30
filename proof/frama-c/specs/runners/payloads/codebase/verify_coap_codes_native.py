"""Exercise all code bytes, length boundaries and actual wrapper/helper calls."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();jobs=[];extra={pathlib.Path(__file__).resolve()}
for item in json.load((b/'coap-codes-contexts.json').open()):
 file,fn,kind=item['file'],item['fn'],item['kind'];d=out/fn;d.mkdir();profile=run/file.replace('/','__');native=profile/'native-command.txt';control=d/'control.c';typ='CoapServerContext' if kind=='server' else 'CoapMessage';msg='actual.object.request' if kind=='server' else 'actual.object'
 s='#include "'+file+'"\n'+r'''#include <assert.h>
#include <stdint.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(size_t)==8 && sizeof(CoapCode)==4 && (CoapCode)-1>0 && sizeof(CoapMessageHeader)==4 && offsetof(CoapMessageHeader,code)==1,"Reviewed CoAP code layout");
int main(void) {
 struct {uint32_t left;@TYPE@ object;uint32_t right;} actual,old;
 const unsigned patterns[]={0,85,170,255};
 const size_t lengths[]={0,1,2,3,4,5,COAP_MAX_MSG_SIZE,SIZE_MAX};
 unsigned calls=0;
 for(unsigned p=0;p<4;p++)for(unsigned input=0;input<256;input++)for(unsigned k=0;k<8;k++) {
  memset(&actual,patterns[p],sizeof actual);@MSG@.length=lengths[k];@MSG@.buffer[1]=input;
  memcpy(&old,&actual,sizeof actual);CoapCode code=(CoapCode)UINT32_MAX;
  error_t error=@FN@(&actual.object,&code);calls++;
  assert(error==(lengths[k]<4 ? ERROR_INVALID_MESSAGE : NO_ERROR));
  assert(code==(lengths[k]<4 ? (CoapCode)UINT32_MAX : (CoapCode)input));
  assert(memcmp(&actual,&old,sizeof actual)==0);
 }
 CoapCode code;
 for(size_t length=0;length<4;length++) {
  @MSG@.length=length;
  assert(@FN@(&actual.object,&code+1)==ERROR_INVALID_MESSAGE);calls++;
  assert(@FN@(&actual.object,NULL)==@NULL_ERROR@);calls++;
 }
'''
 if kind!='raw':s+=r''' @TYPE@ unwritten;
 assert(@FN@(NULL,&code)==ERROR_INVALID_PARAMETER);calls++;
 assert(@FN@(&actual.object+1,NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(@FN@(NULL,NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(@FN@(&unwritten,NULL)==ERROR_INVALID_PARAMETER);calls++;
'''
 expected=8200 if kind=='raw' else 8204
 s+=' assert(calls=='+str(expected)+');printf("calls=%u; full code domain, lengths, null/one-past guards and parent frame passed\\n",calls);\n}\n'
 s=s.replace('@TYPE@',typ).replace('@MSG@',msg).replace('@FN@',fn).replace('@NULL_ERROR@','ERROR_INVALID_MESSAGE' if kind=='raw' else 'ERROR_INVALID_PARAMETER');control.write_text(s);extra|={native,control,profile/'config/net_config.h'};jobs.append((item,d,native,control,expected))
before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);results=[]
for item,d,native,control,expected in jobs:
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control)
 if item['kind']!='raw':a+=['coap/coap_message.c']
 a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(d/'control')];v.command_run(a,d,'compile');v.command_run([str(d/'control')],d,'run');results.append({'function':item['fn'],'calls':expected})
after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'functions':results,'scope':'Actual accessor/wrapper bodies, separate output storage, no protocol-code-domain narrowing or artificial upper bound on reported message length.'});assert before==after;print(sum(x['calls'] for x in results),'actual CoAP code calls passed.')
