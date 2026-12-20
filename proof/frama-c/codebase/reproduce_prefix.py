#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Check the applied prefix fix and reproduce the old defect in a temporary copy."""
import argparse
import ctypes
import hashlib
import json
from pathlib import Path
import subprocess

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=HERE/'out-prefix-fixed-native')
    args=parser.parse_args()
    out=args.out.resolve();out.mkdir(parents=True,exist_ok=True)
    source=ROOT/'ipv4/ipv4_misc.c';before=source.read_bytes();text=before.decode()
    old='mask = ((1 << length) - 1) << (32 - length);'
    new='mask = ((1U << length) - 1U) << (32 - length);'
    if text.count(new)!=1 or old in text:raise ValueError('Expected applied unsigned mask expression')
    unfixed=out/'ipv4_misc_unfixed.c';unfixed.write_text(text.replace(new,old))
    flags=['gcc','-std=c11','-g','-O1','-fsanitize=undefined','-fno-sanitize-recover=all',
           '-ffunction-sections','-fdata-sections','-U__linux__','-U__FreeBSD__',
           '-I../Common','-I.','-Iproof/frama-c/codebase/config','-Iproof/frama-c/config']
    size_max=(1 << (8 * ctypes.sizeof(ctypes.c_size_t)))-1
    record={'source_sha256':hashlib.sha256(before).hexdigest(),'fix_applied':True,
            'size_max':size_max,'commands':{},'unfixed':{},'fixed':{}}
    for tag,unit,lengths in [('unfixed',unfixed,[0,1,16,30,31,32,33]),
                             ('fixed',source,[*range(34),size_max])]:
        binary=out/tag
        command=flags+[str(unit),'../Common/cpu_endian.c',str(HERE/'repro_prefix.c'),'-Wl,--gc-sections','-o',str(binary)]
        record['commands'][tag]=command
        with (out/(tag+'-build.log')).open('w') as stream:
            subprocess.run(command,cwd=ROOT,stdout=stream,stderr=subprocess.STDOUT,check=True,timeout=60)
        for length in lengths:
            run=subprocess.run([str(binary),str(length)],capture_output=True,text=True,timeout=10)
            record[tag][length]={'exit_code':run.returncode,'stderr':run.stderr.strip()}
            bad=tag=='unfixed' and 1<=length<=31
            if bad:
                if run.returncode==0 or 'left shift' not in run.stderr:raise ValueError('Expected UBSan shift failure: '+str(length))
            elif run.returncode:raise ValueError('Unexpected sanitizer failure: '+run.stderr)
    if source.read_bytes()!=before:raise ValueError('Production source changed during reproducer')
    (out/'results.json').write_text(json.dumps(record,indent=2)+'\n')
    print('PASS: fixed production source passes lengths 0..33 and SIZE_MAX; temporary unfixed copy reproduces signed-shift failures.')
    return record

if __name__=='__main__':main()
