"""Check actual HTTP transfer-encoding comparison, field updates and frames."""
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
_Static_assert(sizeof(bool_t)==4 && sizeof(size_t)==8,"Reviewed field widths");
static HttpClientContext context,expected;static unsigned long calls,matches,nonmatches,nulls,readonly_calls,aliases;
static const HttpClientContext readonly_context={.chunkedEncoding=-17,.bodyLen=SIZE_MAX};
static int oracle(const char *s){
 static const char lower[]="chunked",upper[]="CHUNKED";
 if(strlen(s)!=7)return 0;for(unsigned i=0;i<7;i++)if(s[i]!=lower[i]&&s[i]!=upper[i])return 0;return 1;
}
static void check(const char *input,unsigned pattern,int embedded){
 memset(&context,pattern&255,sizeof context);const char *value=input;
 if(embedded){size_t offset=embedded==1?offsetof(HttpClientContext,buffer):embedded==2?offsetof(HttpClientContext,bodyLen):offsetof(HttpClientContext,chunkedEncoding);size_t n=strlen(input)+1;assert(offset+n<=sizeof context);memcpy((unsigned char*)&context+offset,input,n);value=(char*)&context+offset;aliases++;}
 int active=oracle(value);memcpy(&expected,&context,sizeof context);if(active){expected.chunkedEncoding=TRUE;expected.bodyLen=0;matches++;}else nonmatches++;
 assert(httpClientParseTransferEncodingField(&context,value)==NO_ERROR);assert(!memcmp(&context,&expected,sizeof context));calls++;
 if(!active){assert(httpClientParseTransferEncodingField(NULL,input)==NO_ERROR);nulls++;assert(httpClientParseTransferEncodingField((HttpClientContext*)&readonly_context,input)==NO_ERROR);assert(readonly_context.chunkedEncoding==-17 && readonly_context.bodyLen==SIZE_MAX);readonly_calls++;}
}
int main(void){
 assert(setlocale(LC_ALL,"C"));char text[65];const char *word="chunked";
 for(unsigned mask=0;mask<128;mask++){for(unsigned i=0;i<7;i++)text[i]=(mask&(1u<<i))?word[i]-'a'+'A':word[i];text[7]=0;for(int embedded=0;embedded<4;embedded++)check(text,mask,embedded);}
 for(unsigned pos=0;pos<8;pos++)for(unsigned byte=0;byte<=255;byte++){memcpy(text,"chunked",8);text[8]=0;text[pos]=(char)byte;check(text,byte+pos,0);}
 for(unsigned n=0;n<=64;n++)for(unsigned byte=1;byte<=255;byte++){memset(text,byte,n);text[n]=0;check(text,n+byte,0);}
 for(uint32_t sample=0;sample<65536;sample++){unsigned n=sample%65;uint32_t x=sample;for(unsigned i=0;i<n;i++){x=x*1664525u+1013904223u;text[i]=(char)(1+x%255);}text[n]=0;check(text,sample,0);}
 const char *special[]={"gzip, chunked","chunked, gzip"," chunked","chunked ","chunked;foo=bar","identity","","gzip","compress"};
 for(unsigned i=0;i<sizeof special/sizeof special[0];i++)check(special[i],i,0);
 HttpClientContext partial;assert(httpClientParseTransferEncodingField(&partial,"ChUnKeD")==NO_ERROR);assert(partial.chunkedEncoding==TRUE && partial.bodyLen==0);calls++;matches++;
 printf("calls=%lu; matches=%lu; nonmatches=%lu; nulls=%lu; readonly=%lu; aliases=%lu; actual source and libc, C locale, independent ASCII oracle, full byte frames, partial initialization passed\n",calls,matches,nonmatches,nulls,readonly_calls,aliases);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['http/http_client_misc.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(calls|matches|nonmatches|nulls|readonly|aliases)=(\d+);',s)};assert len(counts)==6 and counts['calls']==counts['matches']+counts['nonmatches'];counts.update(actual_source_and_libc=True,locale='C',omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
