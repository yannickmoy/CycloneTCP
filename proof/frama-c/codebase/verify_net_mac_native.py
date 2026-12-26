"""ASan/UBSan MAC setter checks with sequential conversion oracle and allocated source aliases."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();profile=run/'core__net.c';src=profile/'native-command.txt';control=w/'control.c'
control.write_text(r'''#include "core/net.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
_Static_assert(sizeof(MacAddr)==6 && sizeof(Eui64)==8,"Reviewed address layout");
static const NetContext readonly_context;
static unsigned long calls,overlaps,nonsnapshot;
static void conversion(uint8_t *d,const uint8_t *s){
 d[0]=s[0];d[1]=s[1];d[2]=s[2];d[3]=255;d[4]=254;d[5]=s[3];d[6]=s[4];d[7]=s[5];d[0]=(uint8_t)(d[0]^2);
}
static void check(unsigned bits,unsigned mode,int delta,unsigned ro){
 NetContext ctx,oldctx;memset(&ctx,0x39,sizeof ctx);memcpy(&oldctx,&ctx,sizeof ctx);
 NetInterface *iface=malloc(sizeof *iface),*want=malloc(sizeof *want),other,oldother;assert(iface && want);
 memset(iface,0xa7,sizeof *iface);memset(&other,0x65,sizeof other);iface->netContext=ro?(NetContext *)&readonly_context:&ctx;
 MacAddr source,oldsource;for(unsigned k=0;k<6;k++)source.b[k]=(uint8_t)((bits>>((k%2)*8))+k*37);const MacAddr constant=source;const MacAddr *p=&source;
 if(mode==1){iface->macAddr=source;p=&iface->macAddr;}
 if(mode==2)p=&constant;
 if(mode==3){other.macAddr=source;p=&other.macAddr;}
 if(mode==4){MacAddr *typed=(MacAddr *)((unsigned char *)&iface->eui64+delta);*typed=source;p=typed;}
 memcpy(want,iface,sizeof *iface);memcpy(&oldsource,&source,6);memcpy(&oldother,&other,sizeof other);
 const MacAddr *wp=mode==1?&want->macAddr:mode==4?(const MacAddr *)((unsigned char *)&want->eui64+delta):p;
 if(wp!=&want->macAddr)memcpy(&want->macAddr,wp,6);
 conversion(want->eui64.b,wp->b);
 assert(netSetMacAddr(iface,p)==NO_ERROR);calls++;
 assert(memcmp(iface,want,sizeof *iface)==0 && memcmp(&ctx,&oldctx,sizeof ctx)==0 && memcmp(&source,&oldsource,6)==0 && memcmp(&other,&oldother,sizeof other)==0);
 if(mode==4){uint8_t snap[8];conversion(snap,source.b);overlaps++;if(memcmp(snap,iface->eui64.b,8))nonsnapshot++;}
 free(iface);free(want);
}
int main(void){
 for(unsigned bits=0;bits<65536;bits++)for(unsigned mode=0;mode<4;mode++)for(unsigned ro=0;ro<2;ro++)check(bits,mode,0,ro);
 for(unsigned byte=0;byte<256;byte++)for(int delta=-5;delta<=7;delta++)for(unsigned ro=0;ro<2;ro++)check(byte*257,4,delta,ro);
 NetInterface unused;MacAddr unwritten;
 assert(netSetMacAddr(NULL,NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(netSetMacAddr(NULL,&unwritten)==ERROR_INVALID_PARAMETER);calls++;
 assert(netSetMacAddr(NULL,&unwritten+1)==ERROR_INVALID_PARAMETER);calls++;
 assert(netSetMacAddr(&unused,NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(netSetMacAddr(&unused+1,NULL)==ERROR_INVALID_PARAMETER);calls++;
 assert(calls==530949 && overlaps==6656 && nonsnapshot>0);
 printf("actual_calls=%lu; overlap_calls=%lu; sequential_not_snapshot=%lu\n",calls,overlaps,nonsnapshot);
}
''')
extra={src,control,pathlib.Path(__file__),profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 a=shlex.split(src.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['../Common/os_port_none.c','core/ethernet.c','-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(w/'control')];v.command_run(a,w,'compile');v.command_run([str(w/'control')],w,'run')
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
text=(w/'run.log').read_text();assert 'actual_calls=530949; overlap_calls=6656;' in text;v.write_json(w/'result.json',{'actual_calls':530949,'overlap_calls':6656,'nonsnapshot_cases':int(re.search('sequential_not_snapshot=(\\d+)',text)[1]),'scope':'Actual no-RTOS bodies; arbitrary byte pairs on ordinary/constant/embedded/self source cases; all 256 byte patterns at 13 overlapping source offsets in allocated storage initialized through MacAddr; readonly context and complete interface/context/source frames; unused NULL and one-past arguments. Finite native evidence.'});print(text,flush=True)
