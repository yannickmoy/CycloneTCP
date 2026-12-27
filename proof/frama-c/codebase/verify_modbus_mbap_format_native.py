"""Original Modbus MBAP header writers: byte oracle, frames and full-width length endpoints."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();w=args.out.resolve();w.mkdir();src=w/'test.c';src.write_text(r'''
#include "modbus/modbus_client.h"
#include "modbus/modbus_client_misc.h"
#include "modbus/modbus_server.h"
#include "modbus/modbus_server_misc.h"
#include <assert.h>
#include <string.h>
#include <stdio.h>
static void be16(unsigned char *p,unsigned n){p[0]=(n/256)%256;p[1]=n%256;}
int main(void){
 _Static_assert(sizeof(ModbusHeader)==7 && sizeof(size_t)==8 && sizeof(systime_t)==4,"profile");
 size_t lengths[]={0,1,252,253,254,65534,65535,65536,UINT32_MAX,SIZE_MAX-7,SIZE_MAX-6,SIZE_MAX};unsigned long calls=0,rejected=0;
 for(unsigned id=0;id<65536;id++)for(unsigned k=0;k<sizeof(lengths)/sizeof(lengths[0]);k++){
  size_t len=lengths[k];unsigned unit=(id^k)&255;
#if PROOF_MBAP_CLIENT
  struct {unsigned char before[16];ModbusClientContext c;unsigned char after[16];} a,expect;memset(&a,(unsigned char)(id+k),sizeof(a));a.c.transactionId=id;a.c.unitId=unit;systemTicks=(uint32_t)(id*65537U+k);memcpy(&expect,&a,sizeof a);
  unsigned tid=(id+1)%65536;be16(expect.c.requestAdu,tid);be16(expect.c.requestAdu+2,0);be16(expect.c.requestAdu+4,(unsigned)((len%65536+1)%65536));expect.c.requestAdu[6]=unit;expect.c.transactionId=tid;expect.c.requestAduLen=len+7;expect.c.requestAduPos=0;expect.c.timestamp=systemTicks;expect.c.state=MODBUS_CLIENT_STATE_SENDING;
  assert(modbusClientFormatMbapHeader(&a.c,len)==NO_ERROR);assert(memcmp(&a,&expect,sizeof a)==0);
#else
  struct {unsigned char before[16];ModbusClientConnection c;unsigned char after[16];} a,expect;memset(&a,(unsigned char)(id+k),sizeof(a));a.c.requestAduPos=id%2?SIZE_MAX:7;be16(a.c.requestAdu,id);be16(a.c.requestAdu+2,id^0x5a5a);a.c.requestAdu[6]=unit;memcpy(&expect,&a,sizeof a);
  memcpy(expect.c.responseAdu,a.c.requestAdu,4);be16(expect.c.responseAdu+4,(unsigned)((len%65536+1)%65536));expect.c.responseAdu[6]=unit;expect.c.responseAduLen=len+7;expect.c.responseAduPos=0;expect.c.state=MODBUS_CONNECTION_STATE_SEND;
  assert(modbusServerFormatMbapHeader(&a.c,len)==NO_ERROR);assert(memcmp(&a,&expect,sizeof a)==0);
#endif
  calls++;
 }
#if !PROOF_MBAP_CLIENT
 static const ModbusClientConnection ro[7]={{.requestAduPos=0},{.requestAduPos=1},{.requestAduPos=2},{.requestAduPos=3},{.requestAduPos=4},{.requestAduPos=5},{.requestAduPos=6}};
 for(unsigned i=0;i<7;i++)for(unsigned k=0;k<sizeof(lengths)/sizeof(lengths[0]);k++){assert(modbusServerFormatMbapHeader((ModbusClientConnection*)&ro[i],lengths[k])==ERROR_INVALID_LENGTH);rejected++;}
#endif
 printf("calls=%lu rejected=%lu\n",calls,rejected);return 0;
}
''')
extra={pathlib.Path(__file__),src,run/'run-inputs.json'}
for side in ['client','server']:extra|={run/('modbus__modbus_'+side+'_misc.c')/'native-command.txt',run/('modbus__modbus_'+side+'_misc.c')/'config/net_config.h'}
before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 rows=[]
 for side in ['client','server']:
  nd=w/side;nd.mkdir();profile=run/('modbus__modbus_'+side+'_misc.c');cmd=shlex.split((profile/'native-command.txt').read_text());cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','-DPROOF_MBAP_CLIENT='+str(int(side=='client')),'modbus/modbus_'+side+'_misc.c',str(r.parent/'Common/cpu_endian.c'),str(src),'-Wl,--gc-sections','-o',str(nd/'test')]
  if side=='client':cmd+=[str(r.parent/'Common/os_port_none.c')]
  v.command_run(cmd,nd,'compile',120);v.command_run([str(nd/'test')],nd,'run',180);s=(nd/'run.log').read_text();m=re.fullmatch(r'calls=(\d+) rejected=(\d+)\n',s);assert m;n,z=map(int,m.groups());assert n==786432 and z==(0 if side=='client' else 84);rows.append({'side':side,'calls':n,'readonly_rejected':z});print(side,s,flush=True)
 v.write_json(w/'result.json',{'rows':rows,'total_calls':sum(x['calls']+x['readonly_rejected'] for x in rows),'original_target_endian_and_clock':True,'helper_replacements':[],'scope':'Every 16-bit transaction pattern paired with twelve full-width length samples, all unit bytes, server protocol echo and full object/canary frames. Defined metadata wrapping is characterized, not sent over a network.'})
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
