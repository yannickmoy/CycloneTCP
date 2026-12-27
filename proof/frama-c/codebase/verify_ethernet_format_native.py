"""Exercise actual MAC/EUI-64 formatting including caller buffers, overlap and static storage."""
import argparse,pathlib,json,sys,shlex,re,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__ethernet.c';src=profile/'native-command.txt';control=w/'control.c';control.write_text(r'''#include "core/net.h"
#include "core/ethernet.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <stddef.h>
#include <string.h>
_Static_assert(sizeof(MacAddr)==6 && sizeof(Eui64)==8 && _Alignof(MacAddr)==1 && _Alignof(Eui64)==1,"Reviewed packed addresses");
typedef union { MacAddr mac;Eui64 eui;char bytes[64]; } Address;
static unsigned long regular,aliases,static_calls,readonly_calls,partial;
static void oracle(char *out,const uint8_t *bytes,unsigned count){const char hex[]="0123456789ABCDEF";for(unsigned i=0;i<count;i++){out[3*i]=hex[bytes[i]/16];out[3*i+1]=hex[bytes[i]%16];out[3*i+2]=i+1==count?0:'-';}}
static const MacAddr readonly_mac[2]={ {.b={0,1,15,16,171,255}}, {.b={255,128,127,42,16,0}} };
static const Eui64 readonly_eui[2]={ {.b={0,1,15,16,171,255,128,42}}, {.b={255,128,127,42,16,0,1,254}} };
int main(void){
 for(unsigned sample=0;sample<65536;sample++){
  Address address,old;char output[64],wanted[64];uint8_t values[8];
  for(unsigned k=0;k<4;k++){
   for(unsigned j=0;j<8;j++)values[j]=k==0?(j%2?sample/256:sample%256):k==1?sample%256:k==2?(sample+j*17)%256:(sample/256+j*31)%256;
   memset(&address,0xa5,sizeof address);for(unsigned j=0;j<6;j++)address.mac.b[j]=values[j];memcpy(&old,&address,sizeof address);memset(output,0x5a,sizeof output);memcpy(wanted,output,sizeof output);oracle(wanted+k,values,6);assert(macAddrToString(&address.mac,output+k)==output+k);assert(!memcmp(output,wanted,sizeof output) && !memcmp(&address,&old,sizeof address));regular++;
   memset(&address,0xa5,sizeof address);for(unsigned j=0;j<8;j++)address.eui.b[j]=values[j];memcpy(&old,&address,sizeof address);memset(output,0x5a,sizeof output);memcpy(wanted,output,sizeof output);oracle(wanted+k,values,8);assert(eui64AddrToString(&address.eui,output+k)==output+k);assert(!memcmp(output,wanted,sizeof output) && !memcmp(&address,&old,sizeof address));regular++;
   unsigned pos=k==0?0:k==1?1:k==2?4:8;
   memset(&address,0xa5,sizeof address);for(unsigned j=0;j<6;j++)address.mac.b[j]=values[j];memcpy(&old,&address,sizeof address);oracle(old.bytes+pos,values,6);assert(macAddrToString(&address.mac,address.bytes+pos)==address.bytes+pos);assert(!memcmp(&address,&old,sizeof address));aliases++;
   memset(&address,0xa5,sizeof address);for(unsigned j=0;j<8;j++)address.eui.b[j]=values[j];memcpy(&old,&address,sizeof address);oracle(old.bytes+pos,values,8);assert(eui64AddrToString(&address.eui,address.bytes+pos)==address.bytes+pos);assert(!memcmp(&address,&old,sizeof address));aliases++;
  }
  MacAddr mac;Eui64 eui;for(unsigned j=0;j<8;j++){values[j]=(sample+j)%256;eui.b[j]=values[j];if(j<6)mac.b[j]=values[j];}
  char macExpected[18],euiExpected[24];oracle(macExpected,values,6);oracle(euiExpected,values,8);char *mp=macAddrToString(&mac,NULL);assert(!memcmp(mp,macExpected,18));static_calls++;char *ep=eui64AddrToString(&eui,NULL);assert(mp!=ep && !memcmp(mp,macExpected,18) && !memcmp(ep,euiExpected,24));static_calls++;
  mac.b[0]=255;values[0]=255;oracle(macExpected,values,6);assert(macAddrToString(&mac,NULL)==mp && !memcmp(mp,macExpected,18) && !memcmp(ep,euiExpected,24));static_calls++;
  eui.b[0]=0;values[0]=0;oracle(euiExpected,values,8);assert(eui64AddrToString(&eui,NULL)==ep && !memcmp(ep,euiExpected,24) && !memcmp(mp,macExpected,18));static_calls++;
  unsigned pick=sample%2;memset(output,0x5a,sizeof output);memcpy(wanted,output,sizeof output);oracle(wanted,readonly_mac[pick].b,6);assert(macAddrToString(&readonly_mac[pick],output)==output && !memcmp(output,wanted,sizeof output));readonly_calls++;
  memset(output,0x5a,sizeof output);memcpy(wanted,output,sizeof output);oracle(wanted,readonly_eui[pick].b,8);assert(eui64AddrToString(&readonly_eui[pick],output)==output && !memcmp(output,wanted,sizeof output));readonly_calls++;
 }
 struct { MacAddr address;char unused[16]; } partialMac;for(unsigned j=0;j<6;j++)partialMac.address.b[j]=171;char freshMac[18];assert(macAddrToString(&partialMac.address,freshMac)==freshMac);assert(!strcmp(freshMac,"AB-AB-AB-AB-AB-AB"));partial++;
 struct { Eui64 address;char unused[16]; } partialEui;for(unsigned j=0;j<8;j++)partialEui.address.b[j]=205;char freshEui[24];assert(eui64AddrToString(&partialEui.address,freshEui)==freshEui);assert(!strcmp(freshEui,"CD-CD-CD-CD-CD-CD-CD-CD"));partial++;
 printf("regular=%lu; aliases=%lu; static=%lu; readonly=%lu; partial=%lu; actual formatting functions and platform sprintf, independent nibble oracle, all byte pairs, exact terminators and tail frames, overlapping source/output, static reuse and distinct buffers passed\n",regular,aliases,static_calls,readonly_calls,partial);
}
''');extra={src,control,pathlib.Path(__file__),run/'run-inputs.json',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/ethernet.c','-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run');s=(w/'run.log').read_text();counts={key:int(value) for key,value in re.findall(r'(regular|aliases|static|readonly|partial)=(\d+);',s)};assert len(counts)==5;counts.update(actual_source_bodies=True,omitted_definitions=[]);v.write_json(w/'result.json',counts);print(counts,flush=True)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
