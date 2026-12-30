"""Finite DNS cache lookup checks with exhaustive eight-slot filter patterns."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'dns__dns_cache.c';src=w/'test.c';src.write_text(r'''
#include "core/net.h"
#include "dns/dns_cache.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <locale.h>
static NetContext ctx;
static NetInterface iface,other;
static NetInterface roiface;
static const NetContext roctx={.dnsCache={[7]={.state=DNS_STATE_RESOLVED,.type=HOST_TYPE_IPV4,.protocol=HOST_NAME_RESOLVER_DNS,.interface=&roiface}}};
static NetInterface roiface={.netContext=(NetContext *)&roctx};
static unsigned long count,named;
static int fold(unsigned char x){return x>='A'&&x<='Z'?x+32:x;}
static int same(const char *a,const char*b){while(*a&&*b){if(fold(*a)!=fold(*b))return 0;a++;b++;}return *a==*b;}
static DnsCacheEntry *expected(NetInterface *f,const char *name,HostType t,HostnameResolver p){
 for(unsigned i=0;i<DNS_CACHE_SIZE;i++){DnsCacheEntry *e=&f->netContext->dnsCache[i];if(e->state!=DNS_STATE_NONE&&e->interface==f&&(t==HOST_TYPE_ANY||e->type==t)&&(p==HOST_NAME_RESOLVER_ANY||e->protocol==p)&&(!name||same(e->name,name)))return e;}return NULL;
}
static void check(NetInterface *f,const char *name,HostType t,HostnameResolver p){assert(dnsFindEntry(f,name,t,p)==expected(f,name,t,p));if(name)named++;else count++;}
int main(void){
 _Static_assert(DNS_CACHE_SIZE==8,"eight-entry coverage");iface.netContext=&ctx;other.netContext=&ctx;NetInterface iface_before=iface;DnsCacheEntry before[8];
 for(unsigned mask=0;mask<390625;mask++){
  unsigned code=mask;for(unsigned i=0;i<8;i++){DnsCacheEntry *e=&ctx.dnsCache[i];unsigned k=code%5;code/=5;e->state=k?(DnsState)UINT32_MAX:DNS_STATE_NONE;e->interface=k==1?&other:&iface;e->type=k==2?HOST_TYPE_IPV6:HOST_TYPE_IPV4;e->protocol=k==3?HOST_NAME_RESOLVER_MDNS:HOST_NAME_RESOLVER_DNS;}
  memcpy(before,ctx.dnsCache,sizeof(before));
  check(&iface,NULL,HOST_TYPE_IPV4,HOST_NAME_RESOLVER_DNS);check(&iface,NULL,HOST_TYPE_ANY,HOST_NAME_RESOLVER_DNS);check(&iface,NULL,HOST_TYPE_IPV4,HOST_NAME_RESOLVER_ANY);check(&iface,NULL,HOST_TYPE_ANY,HOST_NAME_RESOLVER_ANY);
  assert(memcmp(before,ctx.dnsCache,sizeof(before))==0);assert(memcmp(&iface_before,&iface,sizeof(iface))==0);
 }
 for(unsigned i=0;i<8;i++){ctx.dnsCache[i].state=DNS_STATE_RESOLVED;ctx.dnsCache[i].interface=&iface;ctx.dnsCache[i].type=(HostType)UINT32_MAX;ctx.dnsCache[i].protocol=(HostnameResolver)UINT32_MAX;strcpy(ctx.dnsCache[i].name,i==7?"Example.LOCAL":"other.local");}
 memcpy(before,ctx.dnsCache,sizeof(before));check(&iface,NULL,(HostType)UINT32_MAX,(HostnameResolver)UINT32_MAX);check(&iface,"example.local",(HostType)UINT32_MAX,(HostnameResolver)UINT32_MAX);check(&iface,"missing.local",HOST_TYPE_ANY,HOST_NAME_RESOLVER_ANY);check(&iface,ctx.dnsCache[0].name,HOST_TYPE_ANY,HOST_NAME_RESOLVER_ANY);assert(memcmp(before,ctx.dnsCache,sizeof(before))==0);
 check(&roiface,NULL,HOST_TYPE_IPV4,HOST_NAME_RESOLVER_DNS);check(&roiface,NULL,(HostType)UINT32_MAX,(HostnameResolver)UINT32_MAX);
 assert(strcmp(setlocale(LC_CTYPE,NULL),"C")==0);
 for(unsigned k=0;k<8;k++){
  for(unsigned i=0;i<8;i++){ctx.dnsCache[i].name[0]='~';ctx.dnsCache[i].name[1]=0;}
  for(unsigned x=1;x<256;x++){ctx.dnsCache[k].name[0]=(char)x;memcpy(before,ctx.dnsCache,sizeof(before));for(unsigned y=1;y<256;y++){char query[2]={(char)y,0};check(&iface,query,HOST_TYPE_ANY,HOST_NAME_RESOLVER_ANY);}assert(memcmp(before,ctx.dnsCache,sizeof(before))==0);}
 }
 printf("null_name=%lu named_controls=%lu\n",count,named);return 0;
}
''')
a=shlex.split((profile/'native-command.txt').read_text());a.remove('-fsyntax-only');a=a[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-omit-frame-pointer','dns/dns_cache.c',str(src),'-Wl,--gc-sections','-o',str(w/'test')];extra={pathlib.Path(__file__),src,profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 v.command_run(a,w,'compile',120);v.command_run([str(w/'test')],w,'run',180);s=(w/'run.log').read_text();m=re.fullmatch(r'null_name=(\d+) named_controls=(\d+)\n',s);assert m;n,c=map(int,m.groups());assert n==1562503 and c==520203;v.write_json(w/'result.json',{'null_name':n,'named_controls':c,'original_target_and_libc':True,'helper_replacements':[],'scope':'Exhaustive five-way eight-slot filter patterns at four query wildcard combinations; UINT32_MAX enums, read-only context and three non-null-name controls. Cache and interface preservation. No network activity.'});print(s,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
