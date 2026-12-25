"""Check first active resource lookup with an independent reverse-walk string oracle."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'coap__coap_server_observe.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "coap/coap_server_observe.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0,"Full uint32 count");
static int same(const char *a,const char *b){size_t i=0;while(a[i] && b[i] && (unsigned char)a[i]==(unsigned char)b[i])i++;return (unsigned char)a[i]==(unsigned char)b[i];}
static CoapResource *oracle(CoapServerContext *c,const char *query){CoapResource *result=NULL;for(unsigned i=c->numResources;i>0;i--)if(c->resources[i-1].uri[0] && same(c->resources[i-1].uri,query))result=c->resources+i-1;return result;}
static unsigned long count;
static void check(CoapServerContext *c,CoapResource entries[4],const char *query){CoapServerContext old;CoapResource oldEntries[4];memcpy(&old,c,sizeof old);memcpy(oldEntries,entries,sizeof oldEntries);CoapResource *expect=oracle(c,query);assert(coapServerFindResource(c,query)==expect);count++;assert(memcmp(&old,c,sizeof old)==0);assert(memcmp(oldEntries,entries,sizeof oldEntries)==0);}
int main(void){
 CoapServerContext c;CoapResource entries[4];char longKey[COAP_SERVER_MAX_URI_LEN+1];memset(longKey,'x',sizeof(longKey)-1);longKey[sizeof(longKey)-1]=0;
 const char *names[]={"","a","b","/x"};const char *queries[]={"","a","aa","b","/x","missing","\xff",longKey};unsigned seeds[]={0,127,255};
 for(unsigned si=0;si<3;si++)for(unsigned pattern=0;pattern<256;pattern++){
  memset(&c,seeds[si],sizeof c);memset(entries,255-seeds[si],sizeof entries);c.resources=entries;
  for(unsigned k=0;k<4;k++)strcpy(entries[k].uri,names[(pattern>>(2*k))&3]);
  for(unsigned n=0;n<=4;n++){c.numResources=n;for(unsigned q=0;q<8;q++)check(&c,entries,queries[q]);}
  c.numResources=4;for(unsigned q=0;q<4;q++)check(&c,entries,entries[q].uri);
 }
 for(unsigned seed=0;seed<256;seed++){
  memset(&c,seed,sizeof c);memset(entries,seed,sizeof entries);c.resources=entries;
  for(unsigned k=0;k<4;k++)strcpy(entries[k].uri,names[k]);
  for(unsigned n=0;n<=4;n++){c.numResources=n;for(unsigned q=0;q<8;q++)check(&c,entries,queries[q]);}
  c.numResources=4;strcpy(entries[1].uri,longKey);check(&c,entries,longKey);
 }
 CoapServerContext fresh;CoapResource empty[4];fresh.numResources=0;assert(coapServerFindResource(&fresh,NULL)==NULL);count++;
 fresh.resources=empty+4;assert(coapServerFindResource(&fresh,longKey+sizeof longKey)==NULL);count++;
 fresh.resources=empty;fresh.numResources=4;for(unsigned i=0;i<4;i++)empty[i].uri[0]=0;
 assert(coapServerFindResource(&fresh,NULL)==NULL);count++;assert(coapServerFindResource(&fresh,longKey+sizeof longKey)==NULL);count++;
 assert(count==44292);printf("actual_calls=%lu; first active match, empty/duplicate/prefix/long keys, aliases and complete frames passed\n",count);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'scope':'Independent byte-comparison/reverse-walk first-active-match oracle; all256 four-entry layouts over four strings on three old-state seeds; all256 old byte patterns in another layout; counts0..4, eight queries including empty/prefix/full-capacity/non-ASCII/missing keys; queries alias table; full context/table frames; four minimally initialized zero/inactive controls including NULL and one-past queries.'});print(text)
