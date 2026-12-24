#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
import argparse,hashlib,sys,pathlib,subprocess,json,shlex
root=pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0,str(root/'proof/frama-c/codebase'))
import verify_codebase as d
parser=argparse.ArgumentParser(description='UBSan regression on the actual KSZ8563 32-bit SPI read body.')
parser.add_argument('--out',type=pathlib.Path,required=True)
args=parser.parse_args()
out=args.out.resolve();out.mkdir(parents=True,exist_ok=False)
source=(root/'drivers/switch/ksz8563_driver.c').read_text()
f=next(f for f in d.invmod.definitions(source) if f['name']=='ksz8563ReadSwitchReg32')
body=source[f['start']:f['end']]
main=r'''
static unsigned count, first, asserted, deasserted;
static void select_spi(void) { asserted++; }
static void deselect_spi(void) { deasserted++; }
static uint8_t exchange(uint8_t input) {
 (void)input;
 unsigned index=count++;
 if(index == 4) return (uint8_t)first;
 if(index == 5) return 0x12;
 if(index == 6) return 0x34;
 if(index == 7) return 0x56;
 return 0;
}
int main(void) {
 NetInterface interface = {0};
 const SpiDriver spi = {.assertCs=select_spi,.deassertCs=deselect_spi,.transfer=exchange};
 interface.spiDriver=&spi;
 for(first=0;first<=255;first++) {
  count=asserted=deasserted=0;
  uint32_t value=ksz8563ReadSwitchReg32(&interface,0xffff);
  assert(value == (((uint32_t)first << 24) | 0x123456U));
  assert(count == 8 && asserted == 1 && deasserted == 1);
 }
 interface.spiDriver=0;
 assert(ksz8563ReadSwitchReg32(&interface,0xffff)==0);
 return 0;
}
'''
config=root/'proof/frama-c/codebase/config'
assert body.count('(uint32_t) interface->spiDriver->transfer(0xFF) << 24') == 1
records=[]
for label, text in [('before',body.replace('(uint32_t) interface->spiDriver->transfer(0xFF) << 24','interface->spiDriver->transfer(0xFF) << 24')),('after',body)]:
 p=out/(label+'.c');p.write_text('#include <assert.h>\n#include <strings.h>\n#include "core/net.h"\n#include "drivers/switch/ksz8563_driver.h"\n'+text+'\n'+main)
 command=['gcc','-std=c11','-g','-O1','-fsanitize=undefined','-fno-sanitize-recover=all',*d.native_flags('drivers/switch/ksz8563_driver.c',root.parent/'Common',config),str(p),'-o',str(out/label)]
 (out/(label+'-command.txt')).write_text(shlex.join(command)+'\n')
 build=subprocess.run(command,cwd=root,capture_output=True,text=True);(out/(label+'-build.log')).write_text(build.stdout+build.stderr);build.check_returncode()
 run=subprocess.run([str(out/label)],capture_output=True,text=True);(out/(label+'-run.log')).write_text(run.stdout+run.stderr)
 print(label,'exit',run.returncode,(run.stdout+run.stderr)[:500])
 assert ('left shift of 128 by 24' in run.stderr and run.returncode != 0) if label=='before' else (run.returncode==0)
 records.append({'case':label,'exit_code':run.returncode,'harness_sha256':hashlib.sha256(p.read_bytes()).hexdigest()})

(out/'results.json').write_text(json.dumps({'scope':'Actual extracted production function; deterministic SPI callbacks exercise all 256 high bytes and null-driver branch. The before control removes only the unsigned cast. No hardware refinement claim.', 'source_sha256':hashlib.sha256((root/'drivers/switch/ksz8563_driver.c').read_bytes()).hexdigest(), 'results':records},indent=2)+'\n')
