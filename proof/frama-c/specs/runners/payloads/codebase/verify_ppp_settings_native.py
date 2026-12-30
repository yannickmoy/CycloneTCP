"""Exercise actual PPP defaults and timeout stores with the no-RTOS lock bodies."""
import argparse,pathlib,json,sys,shlex
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'ppp__ppp.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''
#include "ppp/ppp.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(sizeof(systime_t)==4 && (systime_t)-1>0,"Reviewed timeout profile");
static unsigned callbacks;
static error_t randCallback(uint8_t *data,size_t length){callbacks++;return NO_ERROR;}
static bool_t authCallback(NetInterface *interface,const char_t *username){callbacks++;return FALSE;}
int main(void) {
 unsigned defaults=0,timeouts=0;
 struct {uint32_t left;PppSettings settings;uint32_t right;} actual,expected;
 NetInterface interface;NetContext net;PppContext context,old;
 for(unsigned pattern=0;pattern<256;pattern++) {
  memset(&actual,pattern,sizeof actual);actual.settings.interface=&interface+1;
  actual.settings.randCallback=randCallback;actual.settings.authCallback=authCallback;
  memcpy(&expected,&actual,sizeof actual);expected.settings.interface=NULL;
  expected.settings.mru=PPP_DEFAULT_MRU;expected.settings.accm=PPP_DEFAULT_ACCM;
  expected.settings.authProtocol=PPP_AUTH_PROTOCOL_PAP | PPP_AUTH_PROTOCOL_CHAP_MD5;
  expected.settings.randCallback=NULL;expected.settings.authCallback=NULL;
  pppGetDefaultSettings(&actual.settings);defaults++;assert(memcmp(&actual,&expected,sizeof actual)==0);
  pppGetDefaultSettings(&actual.settings);defaults++;assert(memcmp(&actual,&expected,sizeof actual)==0);
 }
 const systime_t values[]={0,1,255,65535,65536,2147483647U,2147483648U,4294967295U};
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned k=0;k<8;k++) {
  memset(&context,pattern,sizeof context);memcpy(&old,&context,sizeof context);old.timeout=values[k];
  interface.pppContext=&context;interface.netContext=&net;
  assert(pppSetTimeout(&interface,values[k])==NO_ERROR);timeouts++;
  assert(memcmp(&context,&old,sizeof context)==0);
  assert(interface.pppContext==&context && interface.netContext==&net);
 }
 for(unsigned k=0;k<8;k++) {
  assert(pppSetTimeout(NULL,values[k])==ERROR_INVALID_PARAMETER);timeouts++;
  interface.pppContext=NULL;interface.netContext=&net+1;
  assert(pppSetTimeout(&interface,values[k])==ERROR_NOT_CONFIGURED);timeouts++;
 }
 assert(callbacks==0 && defaults==512 && timeouts==2064);
 printf("defaults=%u; timeouts=%u; exact fields, complete object frames, early errors and no callback invocation passed\n",defaults,timeouts);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['core/net.c',str(r.parent/'Common/os_port_none.c'),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run');after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'result.json',{'inputs_unchanged':before==after,'defaults_calls':512,'timeout_calls':2064,'actual_no_rtos_locks':True,'scope':'Finite actual-body UBSan controls supplement the independent contracts; callback symbols are never invoked.'});assert before==after;print((out/'run.log').read_text())
