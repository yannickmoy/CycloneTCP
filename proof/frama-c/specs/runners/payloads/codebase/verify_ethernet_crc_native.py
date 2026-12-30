"""Differential native checks of both production CRC branches and read-only frames."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory as inv
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'core__ethernet_misc.c';native=profile/'native-command.txt';control=out/'control.c';source=r/'core/ethernet_misc.c';s=source.read_text();f=next(x for x in inv.definitions(s) if x['name']=='ethCalcCrc');body=s[f['start']:f['end']];i=s.index('static const uint32_t crc32Table[256]');j=s.index('};',i)+2;table=s[i:j];fast=out/'fast.c';fast.write_text('#define ETH_FAST_CRC_SUPPORT ENABLED\n#define ethCalcCrc ethCalcCrcFast\n#include "core/net.h"\n#include "core/ethernet_misc.h"\n_Static_assert(ETH_FAST_CRC_SUPPORT==ENABLED,"Fast branch selected");\n'+table+'\n'+body+'\n')
control.write_text(r'''#include "core/ethernet_misc.c"
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <stdio.h>
#include <string.h>
_Static_assert(ETH_FAST_CRC_SUPPORT==DISABLED && sizeof(uint_t)==4 && sizeof(size_t)==8,"Slow branch and reviewed widths");
_Static_assert((uint_t)UINT_MAX+1U==0 && (size_t)UINT_MAX+1>UINT_MAX,"Counter wraps while a larger length stays above it");
extern uint32_t ethCalcCrcFast(const void *data,size_t length);
static unsigned long count;
static uint32_t reference(const uint8_t *p,size_t n){uint64_t c=UINT64_C(0xffffffff);for(size_t i=0;i<n;i++){c^=p[i];for(unsigned j=0;j<8;j++)c=(c/2)^((c%2)?UINT64_C(0xedb88320):0);}return (uint32_t)(UINT64_C(0xffffffff)^c);}
static void check(const uint8_t *p,size_t n){uint32_t expected=reference(p,n);assert(ethCalcCrc(p,n)==expected);assert(ethCalcCrcFast(p,n)==expected);count+=2;}
int main(void){
 uint8_t buffer[262],saved[262];size_t lengths[]={0,1,2,7,8,15,16,31,32,63,64,127,255};size_t offsets[]={0,1,7};
 for(unsigned seed=0;seed<256;seed++){for(size_t i=0;i<sizeof buffer;i++)buffer[i]=(uint8_t)(seed+37*i);memcpy(saved,buffer,sizeof buffer);for(unsigned oi=0;oi<3;oi++)for(unsigned li=0;li<13;li++){check(buffer+offsets[oi],lengths[li]);assert(memcmp(buffer,saved,sizeof buffer)==0);}}
 for(unsigned word=0;word<65536;word++){buffer[0]=(uint8_t)word;buffer[1]=(uint8_t)(word>>8);memcpy(saved,buffer,sizeof buffer);check(buffer,2);assert(memcmp(buffer,saved,sizeof buffer)==0);}
 check(NULL,0);check(buffer+sizeof buffer,0);static const uint8_t zero[]={0};check(zero,1);static const uint8_t digits[]="123456789";check(digits,9);
 assert(count==151048);printf("actual_calls=%lu; both production branches, full two-byte inputs, lengths0..255 partitions, offsets and complete input frames passed\n",count);
}
''')
extra={native,control,fast,source,profile/'config/net_config.h',pathlib.Path(__file__),run/'run-inputs.json'};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before);a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(control);a+=[str(fast),'-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')]
try:v.command_run(a,out,'compile');v.command_run([str(out/'control')],out,'run')
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);v.write_json(out/'status.json',{'inputs_unchanged':before==after})
assert before==after;text=(out/'run.log').read_text();m=re.search(r'actual_calls=(\d+);',text);assert m;v.write_json(out/'result.json',{'actual_calls':int(m[1]),'per_branch_calls':int(m[1])//2,'scope':'Default bit loop and optional table branch. Fast unit uses exact current function and table text, renamed only at preprocessing. uint64 division/parity reference; all65536 two-byte inputs; all256 byte-pattern seeds with three offsets and thirteen length partitions through255; NULL/one-past zero lengths and const input controls; complete input frames. Native controls are finite, not an algorithm-equivalence proof.','oversized_lengths_executed':False,'counter_width_control':'Static scalar control confirms 32-bit counter wrap versus 64-bit length; no huge allocation or nonterminating CRC call executed.','extracted_body_sha256':__import__('hashlib').sha256(body.encode()).hexdigest(),'extracted_table_sha256':__import__('hashlib').sha256(table.encode()).hexdigest()});print(text)
