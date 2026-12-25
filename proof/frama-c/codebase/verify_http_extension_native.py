"""Exercise actual HTTP suffix comparison with a separate ASCII oracle in C locale."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'http__http_server_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "http/http_server_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <locale.h>
#include <limits.h>
_Static_assert(sizeof(uint_t)==4 && sizeof(size_t)==8 && CHAR_BIT==8,"Reviewed length truncation");
static unsigned fold(unsigned a){return a>='A' && a<='Z' ? a+('a'-'A'):a;}
static size_t length(const char *s){size_t n=0;while(s[n])n++;return n;}
static int expected(const char *a,const char *b){size_t n=length(a),m=length(b);if(n<m)return FALSE;for(size_t i=0;i<m;i++)if(fold((unsigned char)a[n-m+i])!=fold((unsigned char)b[i]))return FALSE;return TRUE;}
static unsigned flip(unsigned a){return a>='a' && a<='z' ? a-('a'-'A') : a>='A' && a<='Z' ? a+('a'-'A'):a;}
int main(void){
 assert(setlocale(LC_ALL,"C")!=NULL);unsigned long calls=0;
 struct {char name[16],extension[16];} data,before;
 for(unsigned seed=0;seed<65536;seed++)for(unsigned prefix=0;prefix<4;prefix++)for(unsigned mode=0;mode<8;mode++){
  unsigned a=seed&255,b=seed>>8;memset(&data,0xA6,sizeof data);
  for(unsigned k=0;k<prefix;k++)data.name[k]=(char)(0xE0+k);
  data.name[prefix]=(char)a;data.name[prefix+1]=(char)b;data.name[prefix+2]=0;
  data.extension[0]=(char)a;data.extension[1]=(char)b;data.extension[2]=0;
  const char *ext=data.extension;
  switch(mode){
   case 1:data.extension[0]=(char)flip(a);data.extension[1]=(char)flip(b);break;
   case 2:data.extension[0]=(char)b;data.extension[1]=0;break;
   case 3:data.extension[0]=(char)a;data.extension[1]=0;break;
   case 4:data.extension[0]=0;break;
   case 5:memcpy(data.extension,"12345678",9);break;
   case 6:ext=data.name;break;
   case 7:ext=data.name+1;break;
  }
  memcpy(&before,&data,sizeof data);int oracle=expected(data.name,ext);assert(httpCompExtension(data.name,ext)==oracle);calls++;assert(memcmp(&data,&before,sizeof data)==0);
 }
 assert(httpCompExtension("","")==TRUE);calls++;
 assert(httpCompExtension("nothtml","html")==TRUE);calls++;
 assert(httpCompExtension("x.TXT",".txt")==TRUE);calls++;
 static const char high[]={(char)0x80,(char)0xFF,0};assert(httpCompExtension(high,high)==TRUE);calls++;
 /* Scalar projections only: no giant string allocation or actual call. */
 size_t large=((size_t)1<<32);uint_t n=(uint_t)(large+7),m=(uint_t)3;assert(n==7 && m==3 && n-m==4);
 n=(uint_t)large;m=1;assert(n<m);
 n=7;m=(uint_t)large;assert(m==0 && n>=m);
 assert(calls==2097156UL);printf("actual_calls=%lu; scalar_projection_controls=3; C locale, all octet pairs, four prefixes/eight modes, self/suffix overlap, frames, readonly controls passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),pathlib.Path('/opt/frama-c/share/frama-c/share/libc/strings.h')};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':2097156,'scalar_projection_controls':3,'scope':'Original body with actual libc in C locale. Separate length/ASCII folding oracle for practical strings; all65536 octet pairs, four prefixes, eight extension/overlap modes (2097152), plus four read-only controls. Full input frames. ASan/UBSan. Three length-only uint32 projections at2^32, not executions on giant strings. Native oracle covers only short lengths and C locale; no universal locale/case-comparison proof.'});print((out/'run.log').read_text())
