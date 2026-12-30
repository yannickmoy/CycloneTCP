"""Check actual Content-Length conversion, bypass and ordered aliased writes."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'http__http_client_misc.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "http/http_client_misc.h"
#include <assert.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <locale.h>
#include <errno.h>
#include <limits.h>
_Static_assert(sizeof(bool_t)==4 && sizeof(size_t)==8 && ULONG_MAX==UINT64_MAX,"Reviewed field widths");
static HttpClientContext context,expected;static unsigned long active,success,invalid,overflows,bypass,readonly_calls,aliases;
static const HttpClientContext readonly_context={.chunkedEncoding=-17,.bodyLen=SIZE_MAX};
static int space(unsigned char c){return c==' '||c=='\t'||c=='\n'||c=='\r'||c=='\v'||c=='\f';}
static unsigned long oracle(const char *text,size_t *end,int *overflow){
 size_t i=0;unsigned long value=0;*overflow=0;while(space((unsigned char)text[i]))i++;int negative=text[i]=='-';if(negative||text[i]=='+')i++;size_t start=i;
 while(text[i]>='0'&&text[i]<='9'){unsigned digit=text[i]-'0';if(value>(ULONG_MAX-digit)/10)*overflow=1;else if(!*overflow)value=value*10+digit;i++;}
 if(i==start){*end=0;return 0;}*end=i;if(*overflow)return ULONG_MAX;return negative?0UL-value:value;
}
static void check(const char *input,unsigned pattern,int embedded){
 memset(&context,pattern&255,sizeof context);context.chunkedEncoding=0;const char *value=input;size_t offset=0;
 if(embedded){offset=embedded==1?offsetof(HttpClientContext,buffer):offsetof(HttpClientContext,bodyLen);size_t n=strlen(input)+1;assert(offset+n<=sizeof context);memcpy((unsigned char*)&context+offset,input,n);value=(char*)&context+offset;aliases++;}
 size_t end;int overflow;unsigned long converted=oracle(value,&end,&overflow);memcpy(&expected,&context,sizeof context);expected.bodyLen=converted;
 unsigned char terminal=embedded?*((unsigned char*)&expected+offset+end):(unsigned char)value[end];error_t wanted=terminal?ERROR_INVALID_SYNTAX:NO_ERROR;
 int initial_errno=(int)(pattern%200)+1;errno=initial_errno;error_t result=httpClientParseContentLengthField(&context,value);assert(result==wanted);assert(errno==(overflow?ERANGE:initial_errno));assert(!memcmp(&context,&expected,sizeof context));active++;overflows+=overflow;if(result)invalid++;else success++;
 if(embedded==2 && pattern==0)printf("alias input=%s; result=%d; body=%zu; end_offset=%zu\n",input,result,context.bodyLen,end);
}
int main(void){
 assert(setlocale(LC_ALL,"C"));char text[96];
 const char *formats[]={"%lu","+%lu","-%lu"," \t%lu","%lux","%lu "};
 for(uint32_t sample=0;sample<65536;sample++){
  unsigned long value=(unsigned long)sample*UINT64_C(0x0001000100010001);
  for(unsigned j=0;j<sizeof formats/sizeof formats[0];j++){snprintf(text,sizeof text,formats[j],value);check(text,sample+j,0);}
  if(sample){uint32_t bits=(sample<<16)|sample;memset(&context,sample&255,sizeof context);memcpy(&context.chunkedEncoding,&bits,sizeof bits);memcpy(&expected,&context,sizeof context);errno=17;assert(httpClientParseContentLengthField(&context,NULL)==NO_ERROR);assert(!memcmp(&context,&expected,sizeof context));assert(errno==17);bypass++;
   assert(httpClientParseContentLengthField((HttpClientContext*)&readonly_context,NULL)==NO_ERROR);assert(readonly_context.chunkedEncoding==-17 && readonly_context.bodyLen==SIZE_MAX);readonly_calls++;}
 }
 const char *special[]={"","x"," ","+","-","+x","-x","0x10","18446744073709551615","18446744073709551616","-18446744073709551616","99999999999999999999999999999999999999","123x","-1","+1","\t42","12 34"};
 for(unsigned i=0;i<sizeof special/sizeof special[0];i++)check(special[i],i,0);
 const char *aliased[]={"x","-1","0","12","1a",""," +1","9999999"};
 for(unsigned pattern=0;pattern<=255;pattern++)for(unsigned j=0;j<sizeof aliased/sizeof aliased[0];j++)for(int layout=1;layout<=2;layout++)check(aliased[j],pattern,layout);
 for(unsigned byte=1;byte<=255;byte++){text[0]=(char)byte;text[1]=0;check(text,byte,0);text[0]='1';text[1]=(char)byte;text[2]=0;check(text,byte,0);}
 HttpClientContext partial;partial.chunkedEncoding=INT_MIN;assert(httpClientParseContentLengthField(&partial,NULL)==NO_ERROR);bypass++;
 printf("active=%lu; success=%lu; invalid=%lu; overflows=%lu; bypass=%lu; readonly=%lu; aliases=%lu; actual libc, independent manual conversion, C locale, ordered alias writes and complete byte frames passed\n",active,success,invalid,overflows,bypass,readonly_calls,aliases);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['http/http_client_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(active|success|invalid|overflows|bypass|readonly|aliases)=(\d+);',s)};assert len(counts)==7 and counts['active']==counts['success']+counts['invalid'];counts.update(actual_source_and_libc=True,locale='C',omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
