"""Original multicast aggregation versus an independent bounded-list reference."""
import argparse,pathlib,json,sys,shlex,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'ipv4__ipv4_multicast.c';src=w/'test.c'
src.write_text(r'''
#include "core/net.h"
#include "core/socket_misc.h"
#include "ipv4/ipv4_multicast.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
#include <limits.h>
_Static_assert(IPV4_MAX_MULTICAST_SOURCES==4 && SOCKET_MAX_MULTICAST_SOURCES==4,"recorded capacity");
static unsigned long calls;
static void add(uint32_t *a,unsigned *n,uint32_t x){for(unsigned i=0;i<*n;i++)if(a[i]==x)return;if(*n<4)a[(*n)++]=x;}
static void del(uint32_t *a,unsigned *n,uint32_t x){for(unsigned i=0;i<*n;i++)if(a[i]==x){for(unsigned j=i+1;j<*n;j++)a[j-1]=a[j];--*n;return;}}
static void check(Ipv4FilterEntry *e,SocketMulticastGroup *g){
 Ipv4FilterEntry before;SocketMulticastGroup gb;memcpy(&before,e,sizeof before);memcpy(&gb,g,sizeof gb);
 uint32_t expected[4];memcpy(expected,e->srcFilter.sources,sizeof expected);unsigned n=e->srcFilter.numSources,mode=e->srcFilterMode;
 if(mode==1 && g->filterMode==1){for(unsigned i=0;i<g->numSources;i++)add(expected,&n,g->sources[i].ipv4Addr);}
 else if(mode==0 && g->filterMode==0){for(unsigned i=0;i<n;){int found=0;for(unsigned j=0;j<g->numSources;j++)if(g->sources[j].length==4 && g->sources[j].ipv4Addr==expected[i])found=1;if(found)i++;else del(expected,&n,expected[i]);}}
 else if(mode==0 && g->filterMode==1){for(unsigned i=0;i<g->numSources;i++)del(expected,&n,g->sources[i].ipv4Addr);}
 else if(mode==1 && g->filterMode==0){mode=0;n=0;for(unsigned i=0;i<g->numSources;i++)add(expected,&n,g->sources[i].ipv4Addr);for(unsigned i=0;i<e->srcFilter.numSources;i++)del(expected,&n,e->srcFilter.sources[i]);}
 ipv4DeriveInterfaceState(e,g);calls++;
 assert(e->srcFilterMode==mode && e->srcFilter.numSources==n);for(unsigned i=0;i<n;i++)assert(e->srcFilter.sources[i]==expected[i]);
 assert(e->addr==before.addr && e->anySourceRefCount==before.anySourceRefCount && e->macFilterConfigured==before.macFilterConfigured);assert(!memcmp(g,&gb,sizeof gb));
 /* The INCLUDE/EXCLUDE branch copies unspecified temporary suffix bytes; inspect only its initialized prefix. */
 if(!(before.srcFilterMode==1 && g->filterMode==0))for(unsigned i=n;i<4;i++)assert(e->srcFilter.sources[i]==expected[i]);
}
static unsigned power(unsigned n){unsigned x=1;while(n--)x*=5;return x;}
int main(void){
 static const uint32_t alphabet[5]={0,1,0x0100007fU,0xfb0000e0U,UINT32_MAX};
 for(unsigned a=0;a<=4;a++)for(unsigned b=0;b<=4;b++)for(unsigned x=0;x<power(a);x++)for(unsigned y=0;y<power(b);y++)for(unsigned m=0;m<4;m++){
  Ipv4FilterEntry e;SocketMulticastGroup g;memset(&e,0xA5,sizeof e);memset(&g,0x5A,sizeof g);e.srcFilterMode=m/2;g.filterMode=m%2;e.srcFilter.numSources=a;g.numSources=b;unsigned z=x;
  for(unsigned i=0;i<a;i++){e.srcFilter.sources[i]=alphabet[z%5];z/=5;}z=y;for(unsigned i=0;i<b;i++){g.sources[i].length=4;g.sources[i].ipv4Addr=alphabet[z%5];z/=5;}check(&e,&g);
 }
 for(unsigned u=0;u<65536;u++)for(unsigned m=0;m<9;m++){
  Ipv4FilterEntry e;SocketMulticastGroup g;memset(&e,0xA5,sizeof e);memset(&g,0x5A,sizeof g);e.srcFilterMode=m/3==2?UINT_MAX:m/3;g.filterMode=m%3==2?UINT_MAX:m%3;e.srcFilter.numSources=u%5;g.numSources=(u/5)%5;
  for(unsigned i=0;i<e.srcFilter.numSources;i++)e.srcFilter.sources[i]=((uint32_t)u<<16)|(u+i)%65536;
  for(unsigned i=0;i<g.numSources;i++){g.sources[i].length=(i+u)%4==0?4:(i+u)%4==1?0:(i+u)%4==2?16:SIZE_MAX;g.sources[i].ipv4Addr=((uint32_t)u<<16)|(u+i)%65536;}check(&e,&g);
 }
 Ipv4FilterEntry saturated={.srcFilterMode=1,.srcFilter={.numSources=4,.sources={1,2,3,4}}};SocketMulticastGroup incoming={.filterMode=1,.numSources=1};incoming.sources[0].length=4;incoming.sources[0].ipv4Addr=5;check(&saturated,&incoming);assert(saturated.srcFilter.numSources==4);for(unsigned i=0;i<4;i++)assert(saturated.srcFilter.sources[i]==i+1);
 printf("ORIGINAL_FILTER_DERIVE calls=%lu capacity_saturation=observed\n",calls);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','ipv4/ipv4_multicast.c','core/socket_misc.c','core/ip.c',str(src),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);command=[str(w/'test')];v.write_json(w/'run.json',command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);(w/'run.log').write_text(cp.stdout+cp.stderr);row={'exit_code':cp.returncode,'expectation_met':cp.returncode==0 and 'ORIGINAL_FILTER_DERIVE calls=' in cp.stdout and not cp.stderr,'qualification':'Original bodies and libc, exhaustive alphabet-five lists/counts/modes plus wide/mixed-length patterns. Only initialized result prefix is inspected after temporary structure assignment.'};v.write_json(w/'result.json',row);print(row,flush=True);assert row['expectation_met']
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
