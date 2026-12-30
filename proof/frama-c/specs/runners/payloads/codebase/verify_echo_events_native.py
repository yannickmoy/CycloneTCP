"""Exercise actual echo event selection and check complete input/output frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'echo__echo_server_misc.c';native=profile/'native-command.txt';control=out/'control.c'
control.write_text(r'''#include "echo/echo_server_misc.c"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(ECHO_SERVER_SUPPORT==ENABLED && sizeof(EchoTcpConnectionState)==4 && (EchoTcpConnectionState)-1>0,"Reviewed enabled unsigned state domain");
int main(void) {
 EchoTcpConnection connection,before;SocketEventDesc event,expected;Socket sockets[2],saved[2];
 Socket *choices[]={NULL,sockets,sockets+1,sockets+2};unsigned calls=0;
 const size_t edges[]={0,1,2,UINT32_MAX,(size_t)UINT32_MAX+1,SIZE_MAX/2,SIZE_MAX-1,SIZE_MAX};
 memset(sockets,0x55,sizeof sockets);memcpy(saved,sockets,sizeof sockets);
 for(unsigned part=0;part<3;part++)for(uint32_t low=0;low<65536;low++)for(unsigned ptr=0;ptr<4;ptr++)for(unsigned branch=0;branch<3;branch++) {
  uint32_t state=part==0?low:part==1?(low<<16):UINT32_MAX-low;
  memset(&connection,low%256,sizeof connection);memset(&event,(low+1)%256,sizeof event);
  connection.state=state;connection.socket=choices[ptr];connection.bufferPos=branch==2?SIZE_MAX:0;connection.bufferLen=branch==1?SIZE_MAX:0;
  memcpy(&before,&connection,sizeof connection);memcpy(&expected,&event,sizeof event);
  if(state==ECHO_TCP_CONNECTION_STATE_OPEN){expected.socket=choices[ptr];expected.eventMask=branch==1?SOCKET_EVENT_TX_READY:SOCKET_EVENT_RX_READY;}
  echoServerRegisterTcpConnectionEvents(&connection,&event);calls++;
  if(state!=ECHO_TCP_CONNECTION_STATE_OPEN){echoServerRegisterTcpConnectionEvents(&connection,NULL);calls++;}
  assert(memcmp(&connection,&before,sizeof connection)==0);assert(memcmp(&event,&expected,sizeof event)==0);
 }
 for(unsigned pattern=0;pattern<256;pattern++)for(unsigned pos=0;pos<8;pos++)for(unsigned len=0;len<8;len++)for(unsigned ptr=0;ptr<4;ptr++) {
  memset(&connection,pattern,sizeof connection);memset(&event,pattern,sizeof event);connection.state=ECHO_TCP_CONNECTION_STATE_OPEN;
  connection.socket=choices[ptr];connection.bufferPos=edges[pos];connection.bufferLen=edges[len];
  memcpy(&before,&connection,sizeof connection);memcpy(&expected,&event,sizeof event);expected.socket=choices[ptr];expected.eventMask=pos<len?SOCKET_EVENT_TX_READY:SOCKET_EVENT_RX_READY;
  echoServerRegisterTcpConnectionEvents(&connection,&event);calls++;
  assert(memcmp(&connection,&before,sizeof connection)==0);assert(memcmp(&event,&expected,sizeof event)==0);
 }
 assert(memcmp(sockets,saved,sizeof sockets)==0);assert(calls==4784116);printf("actual_calls=%u; full connection, event and socket frames passed\n",calls);
}
''')
extra={native,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve()};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m
v.write_json(out/'result.json',{'inputs_unchanged':True,'actual_calls':int(m[1]),'scope':'Actual enabled echo TCP event selection. Three 65536-value uint32 state partitions with three comparison outcomes and four socket identities; all pairs of eight size_t boundary values over 256 object patterns. Inactive NULL output, active NULL/live/one-past socket pointers. Complete connection/event/socket frames checked.'});print(text)
