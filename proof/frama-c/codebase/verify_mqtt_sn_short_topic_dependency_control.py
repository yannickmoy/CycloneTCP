"""Compare a three-byte string allocation with the same string plus unused trailing storage."""
import argparse,pathlib,json,csv,shlex,sys,collections,subprocess
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();fn='mqttSnClientIsShortTopicName';profile=run/'mqtt_sn__mqtt_sn_client_misc.c';target=profile/fn;entry=target/'eva'/fn/'entry.c';src=entry.parent/'command.txt';records=[]
for size in [3,4]:
 work=out/str(size);work.mkdir();control=work/'control.c';control.write_text(r'''#include "mqtt_sn/mqtt_sn_client_misc.c"
#include <__fc_builtin.h>
void proofEvaGeneratedEntry(void) {
 char_t text[SIZE];text[0]=Frama_C_interval(1,127);text[1]=Frama_C_interval(1,127);text[2]=0;
 bool_t result=mqttSnClientIsShortTopicName(text);
 /*@ assert exact: (result==TRUE) <==> (text[0]!='#' && text[0]!='+' && text[1]!='#' && text[1]!='+'); */
}
'''.replace('SIZE',str(size)))
 a=shlex.split(src.read_text());a[a.index(str(entry))]=str(control);a[a.index('-report-csv')+1]=str(work/'properties.csv');a[a.index('-save')+1]=str(work/'eva.sav');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];extra={control,src,profile/'config/net_config.h',pathlib.Path(__file__).resolve(),run/'why3.conf'};extra.update((target/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(work/'inputs-before.json',before)
 try:v.command_run(a,work)
 finally:
  after=v.inputs(extra);v.write_json(work/'inputs-after.json',after);v.write_json(work/'status.json',{'inputs_unchanged':before==after})
 assert before==after;rows=list(csv.DictReader((work/'properties.csv').open(),delimiter='\t'));deps=[x for x in rows if x['function']==fn and x['property kind']=='from clause'];assert len(deps)==1;record={'allocated_size':size,'string_length':2,'dependencies':deps,'inputs_unchanged':True};records.append(record);v.write_json(work/'result.json',record);print('allocation',size,'From',deps[0]['status'],flush=True)
v.write_json(out/'result.json',{'controls':records,'scope':'Same two symbolic positive signed-char octets (1..127), NUL at offset 2, actual target and unchanged string model. Only allocated trailing storage differs. This is a finite-context dependency diagnostic, not a universal proof or libc-model repair.'})
