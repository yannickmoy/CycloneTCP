"""Check actual FTP NOOP/SYST replies and complete object frames under ASan/UBSan."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();results=[]
for item in json.load((b/'ftp-fixed-replies-contexts.json').open()):
 file,fn,reply=[item[x] for x in ['file','fn','reply']];work=out/fn;work.mkdir();profile=run/file.replace('/','__');native=profile/'native-command.txt';command=profile/fn/'command.txt';control=work/'control.c'
 control.write_text(r'''#include "FILE"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
_Static_assert(FTP_SERVER_SUPPORT==ENABLED,"FTP enabled");
int main(void){
 FtpClientConnection connections[3],expected[3];unsigned long calls=0;
 const char text[]=LITERAL;char_t unwritten;static const char_t readonly[]="ignored";
 for(unsigned seed=0;seed<256;seed++)for(unsigned slot=0;slot<3;slot++)for(unsigned mode=0;mode<6;mode++){
  memset(connections,seed,sizeof connections);memcpy(expected,connections,sizeof connections);
  memcpy(expected[slot].response,text,sizeof text);
  char_t *param=mode==0?NULL:mode==1?connections[slot].response:mode==2?connections[slot].response+sizeof text:mode==3?&unwritten:mode==4?&unwritten+1:(char_t *)readonly;
  for(unsigned repetition=0;repetition<2;repetition++){
   FN(&connections[slot],param);calls++;assert(memcmp(connections,expected,sizeof connections)==0);
  }
 }
 FtpClientConnection fresh;FN(&fresh,NULL);calls++;assert(memcmp(fresh.response,text,sizeof text)==0);
 assert(calls==9217UL);printf("actual_calls=%lu; exact reply, 256 full byte patterns, three positions, six parameter shapes, repeated calls, whole-array frames and unwritten output passed\n",calls);
}
'''.replace('FILE',file).replace('LITERAL',json.dumps(reply)).replace('FN',fn))
 extra={native,command,control,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf'}|set((profile/fn/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(work/'inputs-before.json',before)
 try:
  a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(work/'control')];v.command_run(a,work,'compile');v.command_run([str(work/'control')],work,'run')
 finally:
  after=v.inputs(extra);v.write_json(work/'inputs-after.json',after);v.write_json(work/'status.json',{'inputs_unchanged':before==after})
 assert before==after;text=(work/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m and int(m[1])==9217
 result={'function':fn,'actual_calls':int(m[1]),'inputs_unchanged':True,'scope':'Original source and libc, ASan/UBSan. Exact reply including NUL, full array frame, 256 byte patterns, three positions, six unused-param shapes (NULL, output alias, output suffix, unwritten, one-past, read-only), two repeats plus initially unwritten destination. No param dereference; no blanket separation.'};v.write_json(work/'result.json',result);results.append(result);print(fn,text,flush=True)
v.write_json(out/'result.json',{'actual_calls':sum(x['actual_calls'] for x in results),'functions':results})
