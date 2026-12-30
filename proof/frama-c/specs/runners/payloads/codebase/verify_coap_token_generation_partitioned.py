"""Validate actual call-chain memory effects at all sixteen fixed token lengths."""
import argparse,pathlib,json,sys,shlex,csv,collections,subprocess,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--run',type=pathlib.Path,required=True);p.add_argument('--out',type=pathlib.Path,required=True);args=p.parse_args();run=args.run.resolve();out=args.out.resolve();out.mkdir();profile=run/'coap__coap_client_misc.c';target=profile/'coapClientGenerateToken';src=target/'eva/coapClientGenerateToken/command.txt';entry=out/'entry.c';lines=[r'''#include "coap/coap_client_misc.c"
#include <__fc_builtin.h>
#include <stdint.h>
#include <limits.h>
void proofEvaGeneratedEntry(void) {
 NetContext net;CoapClientContext context;context.netContext=&net;
 net.running=Frama_C_interval(INT_MIN,INT_MAX);
 CoapMessageHeader empty;empty.tokenLen=0;
 coapClientGenerateToken(&context,&empty);
 /*@ assert zero_state_unwritten: !\initialized(&net.randState.s[0]); */
 /*@ assert zero_entropy_unwritten: !\initialized(&net.entropy); */
''']
for n in range(16):
 lines += [' {\n uint8_t bytes[sizeof(CoapMessageHeader)+15];CoapMessageHeader *header=(CoapMessageHeader *)bytes;\n',f' header->tokenLen={n};\n',' for(unsigned j=0;j<36;j++)net.randState.s[j]=(uint8_t)Frama_C_interval(0,255);\n net.entropy=(uint32_t)Frama_C_unsigned_long_long_interval(0,UINT32_MAX);\n coapClientGenerateToken(&context,header);\n',f' /*@ assert output_{n}: \\initialized(bytes+(4..{3+n})); */\n',f' /*@ assert length_{n}: header->tokenLen=={n}; */\n',f' /*@ assert code_{n}: !\\initialized(bytes+1); */\n']
 if n<15:lines += [f' /*@ assert suffix_{n}: !\\initialized(bytes+{4+n}); */\n']
 lines += [' }\n']
lines += [r''' static const NetContext readonly={.running=1};
 static const CoapClientContext readonlyClient={.netContext=(NetContext *)&readonly};
 static const CoapMessageHeader readonlyHeader={.tokenLen=0};
 coapClientGenerateToken((CoapClientContext *)&readonlyClient,(CoapMessageHeader *)&readonlyHeader);
 /*@ assert readonly_zero: readonly.running==1; */
 /*@ assert context_other_unwritten: !\initialized(&context.mid); */
}
'''];entry.write_text(''.join(lines));a=shlex.split(src.read_text());a=[str(entry) if x.endswith('/entry.c') else x for x in a];chain='coapClientGenerateToken,netGetRandData,netGenerateRandData,netGenerateRandBit,netLock,netUnlock,osAcquireMutex,osReleaseMutex'
for flag in ['-rte-select','-rte-initialized']:a[a.index(flag)+1]=chain
a[a.index('-report-csv')+1]=str(out/'properties.csv');a[a.index('-save')+1]=str(out/'eva.sav');i=a.index('-eva');a[i:i]=['-deps','-show-indirect-deps','-from-verify-assigns'];native=shlex.split((profile/'native-command.txt').read_text());nativeView=out/'native-context.c';builtin=pathlib.Path('/opt/frama-c/share/frama-c/share/libc/__fc_builtin.h');s=builtin.read_text();assert 'extern int Frama_C_interval(int min, int max)' in s;nativeView.write_text(entry.read_text().replace('#include <__fc_builtin.h>','extern int Frama_C_interval(int min,int max);\nextern unsigned long long Frama_C_unsigned_long_long_interval(unsigned long long min,unsigned long long max);'));native[-1]=str(nativeView);native[1:1]=['-Werror=incompatible-pointer-types','-Werror=implicit-function-declaration'];extra={src,entry,nativeView,builtin,profile/'native-command.txt',profile/'config/net_config.h',run/'run-inputs.json',run/'why3.conf',pathlib.Path(__file__).resolve()}|set((target/'interfaces').glob('*.c'));before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
try:v.command_run(native,out,'native');v.command_run(a,out)
finally:
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
rs=[x for x in csv.DictReader((out/'properties.csv').open(),delimiter='\t') if x['function'] in chain.split(',')+['proofEvaGeneratedEntry']];v.write_json(out/'result.json',{'checks':rs,'inputs_unchanged':True,'scope':'Separate constant-length actual-body calls for all16 bitfield values with fresh output arrays. Arbitrary36-byte states and uint32 entropy reset at each call; full signed running flag; only length bitfield initialized, readonly zero client/header/network, unused header and output suffix bytes remain unwritten. Eva+From only; no universal independent theorem or randomness-quality claim.'});print(dict(collections.Counter((x['function'],x['status']) for x in rs)),flush=True)
if not rs or any(x['status']!='Valid' for x in rs):raise SystemExit(1)
