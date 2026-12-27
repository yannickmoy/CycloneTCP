"""Check actual client/server MBAP parsing against an independent byte-level oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--side',choices=['client','server'],required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();side=args.side;fn='modbus'+side.title()+'ParseMbapHeader';file='modbus/modbus_'+side+'_misc.c';profile=run/('modbus__modbus_'+side+'_misc.c');src=profile/'native-command.txt';field='responseAdu' if side=='client' else 'requestAdu';typ='ModbusClientContext' if side=='client' else 'ModbusClientConnection';minimum=1 if side=='client' else 2
s=r'''#include "core/net.h"
#include "modbus/modbus_SIDE_misc.h"
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(ModbusHeader)==7 && MODBUS_MAX_PDU_SIZE==253 && MODBUS_MAX_ADU_SIZE==260,"Reviewed MBAP layout");
typedef struct { uint64_t before[2];TYPE context;uint64_t after[2]; } Embedded;
static Embedded object,expected;static unsigned long regular,accepted,ignored,shorts,readonly_calls,partial,helpers;
static error_t oracle(TYPE *want){
 if(want->FIELDPos<7)return ERROR_INVALID_LENGTH;
 unsigned length=256u*want->FIELD[4]+want->FIELD[5];
 if(length<MINIMUM)return ERROR_INVALID_LENGTH;
 unsigned protocol=256u*want->FIELD[2]+want->FIELD[3];
 if(protocol!=0)return ERROR_WRONG_IDENTIFIER;
 if(length>254)return ERROR_INVALID_LENGTH;
 UNIT_STORE
 want->FIELDLen=6+length;return NO_ERROR;
}
static void check(unsigned length,unsigned protocol,size_t pos,unsigned pattern){
 memset(&object,pattern&255,sizeof object);object.context.FIELDPos=pos;object.context.FIELD[2]=protocol/256;object.context.FIELD[3]=protocol%256;object.context.FIELD[4]=length/256;object.context.FIELD[5]=length%256;object.context.FIELD[6]=pattern>>8;memcpy(&expected,&object,sizeof object);error_t expected_result=oracle(&expected.context);error_t result=FUNCTION(&object.context);assert(result==expected_result);assert(!memcmp(&object,&expected,sizeof object));regular++;accepted+=result==NO_ERROR;ignored+=result!=NO_ERROR;
}
static const TYPE readonly_context={.FIELDPos=6};
int main(void){
 const unsigned protocols[]={0,1,65535};const unsigned lengths[]={1,2,254,255};
 for(uint32_t sample=0;sample<65536;sample++){
  for(unsigned protocol=0;protocol<3;protocol++)for(unsigned full=0;full<2;full++)check(sample,protocols[protocol],full?SIZE_MAX:7,sample);
  for(unsigned k=0;k<4;k++)check(lengths[k],sample,7,sample);
  for(size_t pos=0;pos<7;pos++){TYPE short_object;short_object.FIELDPos=pos;assert(FUNCTION(&short_object)==ERROR_INVALID_LENGTH && short_object.FIELDPos==pos);shorts++;}
  assert(FUNCTION((TYPE*)&readonly_context)==ERROR_INVALID_LENGTH && readonly_context.FIELDPos==6);readonly_calls++;
  assert(swapInt16((uint16_t)sample)==(uint16_t)((sample%256)*256+sample/256));helpers++;
 }
 TYPE zero;zero.FIELDPos=7;zero.FIELD[4]=0;zero.FIELD[5]=0;assert(FUNCTION(&zero)==ERROR_INVALID_LENGTH);partial++;
 TYPE minimum;minimum.FIELDPos=7;minimum.FIELD[2]=0;minimum.FIELD[3]=0;minimum.FIELD[4]=0;minimum.FIELD[5]=MINIMUM;UNIT_INIT
 assert(FUNCTION(&minimum)==NO_ERROR && minimum.FIELDLen==6+MINIMUM);UNIT_ASSERT
 partial++;
 SERVER_EXTRA
 printf("regular=%lu; accepted=%lu; ignored=%lu; short=%lu; readonly=%lu; partial=%lu; helpers=%lu; actual handler and swap helper, all 16-bit lengths/protocols, exact byte oracle, partial initialization, readonly rejected contexts and embedded whole-object frames passed\n",regular,accepted,ignored,shorts,readonly_calls,partial,helpers);
}
'''
replacements={'SIDE':side,'TYPE':typ,'FIELD':field,'MINIMUM':str(minimum),'FUNCTION':fn,'UNIT_STORE':'want->requestUnitId=want->requestAdu[6];' if side=='server' else '', 'UNIT_INIT':'minimum.requestAdu[6]=255;' if side=='server' else '', 'UNIT_ASSERT':'assert(minimum.requestUnitId==255);' if side=='server' else '', 'SERVER_EXTRA':'TYPE one;one.requestAduPos=7;one.requestAdu[4]=0;one.requestAdu[5]=1;assert(FUNCTION(&one)==ERROR_INVALID_LENGTH);partial++;' if side=='server' else ''}
for key,value in replacements.items():s=s.replace(key,value)
s=s.replace('TYPE',typ).replace('FUNCTION',fn);control=w/'control.c';control.write_text(s);extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[file,str(r.parent/'Common/cpu_endian.c'),'-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(regular|accepted|ignored|short|readonly|partial|helpers)=(\d+);',s)};assert len(counts)==7 and counts['regular']==counts['accepted']+counts['ignored'];counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
