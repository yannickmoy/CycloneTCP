#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Native boundary regressions for the three authorized fixes; no callee stubs."""
import argparse
import hashlib
import json
from pathlib import Path
import shlex
import subprocess
import verify_codebase as driver

HERE=Path(__file__).resolve().parent
ROOT=driver.ROOT
SPIN=r'''
int main(void) {
 const int32_t cases[]={INT32_MIN,-2,-1,0,1,INT32_MAX-1,INT32_MAX};
 for(size_t i=0;i<sizeof(cases)/sizeof(cases[0]);i++)
  for(int commit=0;commit<2;commit++) for(int match=0;match<2;match++) {
   int32_t old=cases[i], n=old;
   int32_t value=match ? old : (old==INT32_MAX ? INT32_MIN : old+1);
   int32_t expected=commit && match ? (old<0 || old==INT32_MAX ? 0 : old+1) : old;
   assert(mibTestAndIncSpinLock(&n,value,commit)==(match ? NO_ERROR : ERROR_INCONSISTENT_VALUE));
   assert(n==expected);
  }
 return 0;
}
'''
DECODE=r'''
static void check(const uint8_t *src,size_t length) {
 uint64_t acc=(src[0]&0x80) ? UINT64_MAX : 0;
 for(size_t i=0;i<length;i++) acc=(acc<<8)|src[i];
 int64_t expected=(uint32_t)acc;
 if(expected>INT32_MAX) expected-=INT64_C(4294967296);
 int32_t value=123;
 assert(snmpDecodeInt32(src,length,&value)==NO_ERROR);
 assert(value==expected);
}
int main(void) {
 uint8_t src[8]={0}; int32_t value=123; uint32_t seed=17;
 assert(snmpDecodeInt32(NULL,1,&value)==ERROR_INVALID_PARAMETER && value==123);
 assert(snmpDecodeInt32(src,1,NULL)==ERROR_INVALID_PARAMETER);
 assert(snmpDecodeInt32(src,0,&value)==ERROR_INVALID_PARAMETER && value==123);
 for(unsigned x=0;x<256;x++){src[0]=(uint8_t)x;check(src,1);}
 for(unsigned x=0;x<65536;x++){src[0]=(uint8_t)(x>>8);src[1]=(uint8_t)x;check(src,2);}
 const uint8_t edges[][4]={{0x80,0,0,0},{0x7f,0xff,0xff,0xff},{0xff,0xff,0xff,0xff},{0,0,0,0}};
 for(size_t i=0;i<4;i++) check(edges[i],4);
 for(size_t length=1;length<=8;length++) for(unsigned k=0;k<2000;k++) {
  for(size_t j=0;j<length;j++){seed=seed*UINT32_C(1664525)+UINT32_C(1013904223);src[j]=(uint8_t)(seed>>24);}
  check(src,length);
 }
 union {int32_t value;uint8_t bytes[4];} aliased;
 aliased.bytes[0]=0;aliased.bytes[1]=0;aliased.bytes[2]=0;aliased.bytes[3]=42;
 assert(snmpDecodeInt32(aliased.bytes,4,&aliased.value)==NO_ERROR && aliased.value==42);
 return 0;
}
'''
HTTP=r'''
int main(void) {
 static HttpClientContext c;
 const size_t cases[]={0,1,9,10,99,100,UINT32_MAX,(size_t)UINT32_MAX+1,SIZE_MAX-1,SIZE_MAX};
 char expected[128];
 assert(httpClientSetContentLength(NULL,SIZE_MAX)==ERROR_INVALID_PARAMETER);
 memset(&c,0,sizeof(c));c.requestState=HTTP_REQ_STATE_INIT;
 assert(httpClientSetContentLength(&c,SIZE_MAX)==ERROR_WRONG_STATE);
 for(size_t i=0;i<sizeof(cases)/sizeof(cases[0]);i++) {
  memset(&c,0,sizeof(c));c.requestState=HTTP_REQ_STATE_FORMAT_HEADER;
  memcpy(c.buffer,"\r\n",3);c.bufferLen=2;
  int count=snprintf(expected,sizeof(expected),"Content-Length: %zu\r\n\r\n",cases[i]);
  assert(count>0 && (size_t)count<sizeof(expected));
  assert(httpClientSetContentLength(&c,cases[i])==NO_ERROR);
  assert(strcmp(c.buffer,expected)==0 && c.bufferLen==(size_t)count && c.bodyLen==cases[i]);
  size_t growth=(size_t)count-2;
  for(unsigned extra=0;extra<2;extra++) {
   memset(&c,0,sizeof(c));c.requestState=HTTP_REQ_STATE_FORMAT_HEADER;
   c.bufferLen=HTTP_CLIENT_BUFFER_SIZE-growth+extra;size_t old=c.bufferLen;
   error_t rc=httpClientSetContentLength(&c,cases[i]);
   if(!extra) { assert(rc==NO_ERROR && c.bufferLen==HTTP_CLIENT_BUFFER_SIZE);assert(strcmp(c.buffer+old-2,expected)==0); }
   else assert(rc==ERROR_BUFFER_OVERFLOW && c.bufferLen==old);
  }
 }
 memset(&c,0,sizeof(c));c.requestState=HTTP_REQ_STATE_FORMAT_HEADER;
 assert(httpClientSetContentLength(&c,0)==ERROR_INVALID_SYNTAX);
 c.bufferLen=2;c.chunkedEncoding=TRUE;c.bodyLen=123;
 assert(httpClientSetContentLength(&c,SIZE_MAX)==NO_ERROR && c.bodyLen==123);
 return 0;
}
'''

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--out',type=Path,default=HERE/'out-runtime-fix-checks')
 args=ap.parse_args();out=args.out.resolve();out.mkdir(parents=True,exist_ok=False)
 cases=[('spinlock','mibs/mib_common.c',['mibTestAndIncSpinLock'],['mibs/mib_common.h'],SPIN),
        ('signed_decode','snmp/snmp_agent_message.c',['snmpDecodeInt32'],['snmp/snmp_agent.h','snmp/snmp_agent_message.h'],DECODE),
        ('http','http/http_client.c',['httpClientAddHeaderField','httpClientSetContentLength'],['http/http_client.h','http/http_client_misc.h'],HTTP)]
 results=[]
 for slug,file,names,headers,main_c in cases:
  folder=out/slug;folder.mkdir();config=folder/'config';config.mkdir()
  source=(ROOT/file).read_text();overrides=driver.entry_overrides(file,source)
  (config/'net_config.h').write_text('#include "'+str(HERE/'config/net_config.h')+'"\n'+''.join('#undef '+k+'\n#define '+k+' '+v+'\n' for k,v in overrides.items()))
  units=[(file,names)]
  if slug=='http':units.insert(0,('http/http_client_misc.c',['httpClientParseConnectionField','httpClientParseTransferEncodingField','httpClientParseContentLengthField']))
  bodies=[];hashes={}
  for unit,selected in units:
   text=(ROOT/unit).read_text();defs={f['name']:f for f in driver.invmod.definitions(text)};hashes[unit]=driver.digest(ROOT/unit)
   for name in selected:
    f=defs[name];bodies.append(text[f['start']:f['end']])
  generated='#include <assert.h>\n#include <limits.h>\n#include <strings.h>\n#include "core/net.h"\n'+''.join('#include "'+h+'"\n' for h in headers)+'\n'.join(bodies)+'\n'+main_c
  p=folder/'check.c';p.write_text(generated)
  cmd=['gcc','-std=c11','-Wall','-Wextra','-Werror=format','-g','-O1','-fsanitize=address,undefined','-fno-sanitize-recover=all',*driver.native_flags(file,ROOT.parent/'Common',config),str(p),'-o',str(folder/'check')]
  (folder/'command.txt').write_text(shlex.join(cmd)+'\n')
  with (folder/'build.log').open('w') as stream:subprocess.run(cmd,cwd=ROOT,stdout=stream,stderr=subprocess.STDOUT,check=True,timeout=60)
  with (folder/'run.log').open('w') as stream:subprocess.run([str(folder/'check')],cwd=ROOT,stdout=stream,stderr=subprocess.STDOUT,check=True,timeout=60)
  results.append({'case':slug,'status':'passed','source_sha256':hashes,'harness_sha256':hashlib.sha256(generated.encode()).hexdigest(),'stubs':False})
  print(slug+': passed',flush=True)
 (out/'results.json').write_text(json.dumps(results,indent=2)+'\n')
 return 0

if __name__=='__main__':raise SystemExit(main())
