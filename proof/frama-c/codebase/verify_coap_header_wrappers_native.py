"""Check nullable header-setting wrappers against arithmetic byte and whole-object frame oracles."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for item in json.load((b/'coap-header-wrappers-contexts.json').open()):
 fn=item['fn'];w=out/fn;w.mkdir();profile=run/item['file'].replace('/','__');native=profile/'native-command.txt';control=w/'control.c';container='CoapServerContext' if item['server'] else 'CoapMessage';typ='CoapMessageType' if item['kind']=='type' else 'CoapCode';message='((o)->response)' if item['server'] else '(*(o))';readonly=','.join('{.response={.length='+str(n)+'}}' if item['server'] else '{.length='+str(n)+'}' for n in range(4))
 prefix=f'#include "{item["file"]}"\n#include <assert.h>\n#include <stdint.h>\n#include <stdio.h>\n#include <string.h>\ntypedef {container} Container;\ntypedef {typ} Value;\n#define MSG(o) {message}\n#define CALL(o,v) {fn}((o),(Value)(v))\n#define KIND_TYPE {int(item["kind"]=="type")}\n'
 text=r'''_Static_assert(sizeof(CoapMessageHeader)==4 && sizeof(size_t)==8 && sizeof(Value)==4 && (Value)-1>0,"Reviewed CoAP layout");
static void check(Container *object,uint32_t value){
 Container expected;memcpy(&expected,object,sizeof expected);
 if(MSG(&expected).length>=4){if(KIND_TYPE)MSG(&expected).buffer[0]=(uint8_t)((MSG(&expected).buffer[0]/64)*64+(value%4)*16+MSG(&expected).buffer[0]%16);else MSG(&expected).buffer[1]=(uint8_t)(value%256);}
 error_t result=CALL(object,value);assert(result==(MSG(&expected).length<4?ERROR_INVALID_MESSAGE:NO_ERROR));assert(memcmp(object,&expected,sizeof expected)==0);
}
int main(void){
 unsigned long calls=0;Container object;const uint32_t high[]={0,UINT32_C(0x80000000),UINT32_C(0xffff0000)};
 for(uint32_t low=0;low<65536;low++)for(unsigned partition=0;partition<3;partition++)for(unsigned li=0;li<4;li++){
  size_t lengths[]={4,sizeof(MSG(&object).buffer),((size_t)1)<<32,SIZE_MAX};memset(&object,(low+partition)%256,sizeof object);MSG(&object).length=lengths[li];MSG(&object).buffer[0]=(uint8_t)((low>>(li%2?8:0))+85*partition);check(&object,high[partition]|low);calls++;
 }
 for(unsigned first=0;first<256;first++)for(unsigned value=0;value<256;value++){
  memset(&object,(first+value)%256,sizeof object);MSG(&object).length=4;MSG(&object).buffer[0]=(uint8_t)first;MSG(&object).buffer[1]=(uint8_t)(255-first);check(&object,value);calls++;
 }
 for(unsigned n=0;n<4;n++)for(unsigned first=0;first<256;first++)for(unsigned choice=0;choice<4;choice++){
  uint32_t values[]={0,255,UINT32_C(0x80000000),UINT32_MAX};memset(&object,first,sizeof object);MSG(&object).length=n;check(&object,values[choice]);calls++;
 }
 static const Container readonly[4]={READONLY};
 for(unsigned n=0;n<4;n++){
  Container unwritten;MSG(&unwritten).length=n;assert(CALL(&unwritten,UINT32_MAX)==ERROR_INVALID_MESSAGE);calls++;
  assert(CALL((Container *)&readonly[n],UINT32_MAX)==ERROR_INVALID_MESSAGE);calls++;
 }
 Container fresh;MSG(&fresh).length=SIZE_MAX;
 if(KIND_TYPE){MSG(&fresh).buffer[0]=255;assert(CALL(&fresh,256)==NO_ERROR);assert(MSG(&fresh).buffer[0]==207);}
 else{assert(CALL(&fresh,UINT32_MAX)==NO_ERROR);assert(MSG(&fresh).buffer[1]==255);}
 calls++;
 uint32_t absent[]={0,255,UINT32_C(0x80000000),UINT32_MAX};for(unsigned k=0;k<4;k++){assert(CALL(NULL,absent[k])==ERROR_INVALID_PARAMETER);calls++;}
 assert(calls==856077UL);printf("actual_calls=%lu; null, readonly/unwritten short, full enum partitions and byte/frame oracles passed\n",calls);
}
''';control.write_text(prefix+text.replace('READONLY',readonly));extra={native,control,run/'run-inputs.json',profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
 try:
  a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['coap/coap_message.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run')
 finally:
  after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
 result={'function':fn,'actual_calls':856077,'inputs_unchanged':True};v.write_json(w/'result.json',result);results.append(result);print(fn,(w/'run.log').read_text(),flush=True)
v.write_json(out/'result.json',{'functions':results,'actual_calls':sum(x['actual_calls'] for x in results),'scope':'Actual wrappers and setters with ASan/UBSan. Per function: all65536 low enum parts in three uint32 high partitions/four long lengths, all256x256 first-byte/value pairs, all short lengths/256fill patterns/four enum values, four unwritten/four readonly short controls, one minimal success and four NULL controls. Arithmetic output-byte oracle and full message/server-context byte frames.'})
