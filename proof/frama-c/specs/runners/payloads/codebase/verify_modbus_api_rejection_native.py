"""Original Modbus API reject paths; abort sentinels detect transaction-path entry."""
import argparse,pathlib,json,sys,shlex,subprocess,re,resource
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v;import inventory
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--candidate',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();parent=args.candidate.resolve();w=args.out.resolve();w.mkdir();profile=run/'modbus__modbus_client.c';meta=json.loads((parent/'targets.json').read_text());src=w/'test.c';prod=(r/'modbus/modbus_client.c').read_text();helpers=set()
for x in meta:
 f=next(a for a in inventory.definitions(prod) if a['name']==x['name']);helpers.update(re.findall(r'\b(modbusClient\w+)\(',prod[f['body_start']:f['end']]))
stubs=''
for rel in ['modbus/modbus_client_pdu.c','modbus/modbus_client_misc.c']:
 s=(r/rel).read_text(encoding='latin-1')
 for f in inventory.definitions(s):
  if f['name'] in helpers:stubs+=s[f['start']:f['body_start']]+' abort(); }\n'
assert stubs.count('abort();')==len(helpers)==21
cases='';positive=''
for j,x in enumerate(meta):
 fn=x['name'];vals={};valid={}
 for decl,arg in zip(x['declarations'],x['arguments']):
  if arg=='context':vals[arg]='&ctx';valid[arg]='&ctx'
  elif arg in x['pointers']:vals[arg]='('+decl.rsplit(arg,1)[0].strip()+')(&cell+1)';valid[arg]=vals[arg]
  elif arg in x['limits']:vals[arg]='q';valid[arg]='1'
  elif 'bool_t' in decl:vals[arg]='(bool_t)(u&1 ? -(int)u : (int)u)';valid[arg]='1'
  else:vals[arg]='(uint16_t)(u*257U+17U)';valid[arg]='17'
 def call(vs):return fn+'('+','.join(vs[a] for a in x['arguments'])+')'
 cases+='{for(unsigned u=0;u<65536U;u++){uint_t q=u;memset(&ctx,0xA5,sizeof ctx);ctx.state=(ModbusClientState)(u<2 ? u : u+4);memcpy(&before,&ctx,sizeof ctx);cell=(uint16_t)u;uint16_t saved=cell;\n'
 # General inactive state, valid and invalid quantities; no output touched.
 invalid=' || '.join('q<1 || q>'+str(lim) for lim in x['limits'].values()) or '0'
 cases+='assert('+call(vals)+'== (('+invalid+') ? ERROR_INVALID_PARAMETER:ERROR_NOT_CONNECTED));calls++;assert(!memcmp(&before,&ctx,sizeof ctx) && cell==saved);\n'
 for ptr in x['pointers']:
  vs=vals.copy();vs[ptr]='NULL';cases+='assert('+call(vs)+'==ERROR_INVALID_PARAMETER);calls++;\n'
 # Each quantity guard independently, and boundary extremes with one-past context.
 for q,lim in x['limits'].items():
  vs=valid.copy();vs[q]='q';cases+='assert('+call(vs)+'== ((q<1 || q>'+str(lim)+')?ERROR_INVALID_PARAMETER:ERROR_NOT_CONNECTED));calls++;\n'
  vs['context']='&ctx+1';cases+='if(q<1 || q>'+str(lim)+'){assert('+call(vs)+'==ERROR_INVALID_PARAMETER);calls++;}\n'
 cases+='assert(!memcmp(&before,&ctx,sizeof ctx) && cell==saved);}\n'
 cases+='static const ModbusClientContext ro={.state=MODBUS_CLIENT_STATE_CONNECTING};unsigned u=17;uint_t q=1;'
 vs=valid.copy();vs['context']='(ModbusClientContext *)&ro';cases+='assert('+call(vs)+'==ERROR_NOT_CONNECTED);calls++;\n'
 for q,lim in x['limits'].items():
  for n in [0,lim+1,4294967295,4294967289]:
   vs=valid.copy();vs['context']='(ModbusClientContext *)(&ro+1)';vs[q]=str(n)+'U';cases+='assert('+call(vs)+'==ERROR_INVALID_PARAMETER);calls++;\n'
 cases+='}\n'
 for k,state in enumerate(['MODBUS_CLIENT_STATE_CONNECTED','MODBUS_CLIENT_STATE_SENDING','MODBUS_CLIENT_STATE_COMPLETE']):positive+='if(mode=='+str(1+3*j+k)+'){memset(&ctx,0,sizeof ctx);ctx.state='+state+';unsigned u=17;uint_t q=1;(void)'+call(valid)+';return 99;}\n'
src.write_text('#include "modbus/modbus_client.h"\n#include "modbus/modbus_client_pdu.h"\n#include "modbus/modbus_client_misc.h"\n#include <assert.h>\n#include <string.h>\n#include <stdio.h>\n#include <stdlib.h>\n'+stubs+'\nint main(int argc,char **argv){assert(argc==2);int mode=atoi(argv[1]);unsigned long calls=0;ModbusClientContext ctx,before;uint16_t cell;\nif(mode==0){'+cases+'printf("ORIGINAL_API_REJECTION calls=%lu\\n",calls);return 0;}\n'+positive+'if(mode==31)abort();return 98;}\n')
extra={pathlib.Path(__file__),src,parent/'targets.json',run/'run-inputs.json',profile/'native-command.txt',profile/'config/net_config.h'};before=v.inputs(extra);v.write_json(w/'inputs-before.json',before)
try:
 cmd=shlex.split((profile/'native-command.txt').read_text());cmd[0]='gcc';cmd.remove('-fsyntax-only');cmd=cmd[:-1]+['-O1','-g','-fno-inline','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-fno-omit-frame-pointer','modbus/modbus_client.c',str(src),'-Wl,--gc-sections','-o',str(w/'test')];v.command_run(cmd,w,'compile',120);rows=[];resource.setrlimit(resource.RLIMIT_CORE,(0,0))
 for mode in range(32):
  command=[str(w/'test'),str(mode)];v.write_json(w/('run-'+str(mode)+'.json'),command);cp=subprocess.run(command,capture_output=True,text=True,timeout=60);(w/('run-'+str(mode)+'.log')).write_text(cp.stdout+cp.stderr);ok=(cp.returncode==0 and 'ORIGINAL_API_REJECTION calls=' in cp.stdout and not cp.stderr) if mode==0 else cp.returncode==-6;row={'mode':mode,'exit_code':cp.returncode,'expectation_met':ok};rows.append(row);print(row,flush=True)
 v.write_json(w/'result.json',{'results':rows,'transaction_abort_sentinels':sorted(helpers),'qualification':'Original target bodies; transaction helper sentinels must remain unreachable for accepted rejection calls. Thirty positive cases and one direct abort confirm detection; transaction implementations are not proved.'});assert all(x['expectation_met'] for x in rows)
finally:
 after=v.inputs(extra);v.write_json(w/'inputs-after.json',after);assert before==after
