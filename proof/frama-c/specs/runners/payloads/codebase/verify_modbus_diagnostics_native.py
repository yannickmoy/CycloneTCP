"""DEBUG-enabled original diagnostic short exits and genuine logging-positive controls."""
import argparse,pathlib,json,sys,shlex,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();parent=args.candidate.resolve();w=args.out.resolve();w.mkdir();profile=run/'modbus__modbus_debug.c';src=w/'test.c';meta=json.loads((parent/'targets.json').read_text());cases='';count_expression=[]
for j,x in enumerate(meta):
 typ=x['type'] if x['type']!='void' else 'uint8_t';fn=x['name'];bound=x['bound'];cases+='{static const '+typ+' ro={0};'+typ+' partial;memset(&partial,0xA5,sizeof partial);unsigned char before[sizeof partial];memcpy(before,&partial,sizeof partial);for(size_t length=0;length<'+bound+';length++){'
 for ptr in ['NULL','&ro','&ro+1','&partial']:cases+='assert('+fn+'('+ptr+',length)==ERROR_INVALID_LENGTH);calls++;'
 cases+='assert(memcmp(before,&partial,sizeof partial)==0);}}\n';count_expression+=['4*('+bound+')']
src.write_text('#include "modbus/modbus_debug.h"\n#include <assert.h>\n#include <string.h>\n#include <stdio.h>\nint main(int argc,char **argv){assert(argc==2);unsigned long calls=0;if(argv[1][0]==\'0\'){\n'+cases+'assert(calls=='+ '+'.join(count_expression)+');printf("ORIGINAL_DEBUG_SHORT calls=%lu\\n",calls);return 0;}\n'+r'''
static const ModbusReadCoilsReq request={.functionCode=1,.startingAddr=HTONS(42),.quantityOfCoils=HTONS(8)};
static const ModbusExceptionResp response={.functionCode=0x81,.exceptionCode=1};
assert(modbusDumpRequestPdu(&request,sizeof request)==NO_ERROR);
assert(modbusDumpResponsePdu(&response,sizeof response)==NO_ERROR);
assert(modbusDumpExceptionResp(&response,sizeof response)==NO_ERROR);
puts("DEBUG_POSITIVE_CALLS=3");return 0;
}
''')
extra={pathlib.Path(__file__),src,parent/'targets.json',run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','modbus/modbus_debug.c',str(r.parent/'Common/cpu_endian.c'),str(r.parent/'Common/debug.c'),str(r.parent/'Common/os_port_none.c'),str(src),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);rows=[]
 for mode in [0,1]:
  command=[str(w/'test'),str(mode)];v.write_json(w/('run-'+str(mode)+'.json'),command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);log=cp.stdout+cp.stderr;(w/('run-'+str(mode)+'.log')).write_text(log);ok=(cp.returncode==0 and 'ORIGINAL_DEBUG_SHORT calls=' in cp.stdout and not cp.stderr) if mode==0 else (cp.returncode==0 and 'DEBUG_POSITIVE_CALLS=3' in cp.stdout and 'Starting Address = 42' in cp.stderr and cp.stderr.count('Exception Code = 1')==2);row={'mode':mode,'exit_code':cp.returncode,'expectation_met':ok,'stderr_bytes':len(cp.stderr)};rows.append(row);print(row,flush=True)
 v.write_json(w/'result.json',{'results':rows,'original_target_helpers':True,'checks':'Every below-header length with NULL, readonly, one-past and mutable initialized arguments; no logs on rejection. Three real DEBUG logging controls using original dump/endian/debugDisplayArray/no-RTOS sources.'});assert all(x['expectation_met'] for x in rows)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
