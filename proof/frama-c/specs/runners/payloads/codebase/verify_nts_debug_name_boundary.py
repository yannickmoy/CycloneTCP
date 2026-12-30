"""Source-linked index-width checks and finite actual debug lookup calls."""
import argparse,pathlib,json,sys,shlex,re
r=pathlib.Path.cwd();b=r/'proof/frama-c/codebase';sys.path.insert(0,str(b));import verify_response_body as v,inventory
ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--run',type=pathlib.Path,required=True);ap.add_argument('--out',type=pathlib.Path,required=True);args=ap.parse_args();run=args.run.resolve();work=args.out.resolve();work.mkdir();results=[]
for item in json.load((b/'nts-debug-name-contexts.json').open()):
 file,fn,prefix,typ=item['file'],item['fn'],item['prefix'],item['type'];out=work/fn;out.mkdir();profile=run/file.replace('/','__');src=profile/fn/'command.txt';native=profile/'native-command.txt'
 s=(r/file).read_text();f=next(x for x in inventory.definitions(s) if x['name']==fn);body=s[f['body_start']:f['end']]
 for text in ['uint_t i;','for(i = 0; i < paramListLen; i++)','if(paramList[i].value == value)','return paramList[i].name;','return defaultName;']:assert text in body
 assert 'size_t paramListLen' in f['signature'] and re.search(r'uint_t value;\s*const char_t \*name;',(r/(file[:-2]+'.h')).read_text())
 v.write_json(out/'source-link.json',{'signature':f['signature'],'index':'uint_t','count':'size_t','field':'uint_t','argument':'A valid table of length UINT_MAX+1 whose values are all zero, searched for one, never matches. Every representable index passes the guard and unsigned increment wraps. No huge-table call or whole-function nontermination proof is claimed.'})
 table_entries=','.join('{'+name+',arraysize('+name+')}' for name in item['tables'])
 h=out/'control.c';h.write_text(('#include "'+file+'"\n'+r"""
#include <assert.h>
#include <stdint.h>
#include <limits.h>
#include <string.h>
#include <stdio.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(size_t)==8 && sizeof(((@TYPE@ *)0)->value)==4,"Reviewed index/count/key widths");
int main(void) {
 struct Table {const @TYPE@ *p;size_t n;} tables[]={@TABLE_ENTRIES@};
 unsigned calls=0;
 unsigned table_count=sizeof tables/sizeof tables[0],entry_count=0;
 for(unsigned t=0;t<table_count;t++)entry_count+=tables[t].n;
 for(unsigned t=0;t<table_count;t++)for(unsigned test=0;test<259+3*tables[t].n;test++) {
  uint_t value=test==258 ? UINT32_MAX : test;
  if(test>=259){unsigned choice=test-259;value=tables[t].p[choice/3].value+(uint_t)(choice%3)-1;}const char *expected=NULL;int found=0;
  for(size_t k=tables[t].n;k>0;k--)if(tables[t].p[k-1].value==value){expected=tables[t].p[k-1].name;found=1;}
  const char *actual=@FN@(value,tables[t].p,tables[t].n);
  if(found)assert(actual==expected);else assert(strcmp(actual,"Unknown")==0);calls++;
 }
 char payload[1];@TYPE@ entries[3];entries[0].value=7;entries[1].value=7;entries[2].value=9;entries[0].name=payload;entries[2].name=NULL;
 assert(@FN@(7,entries,3)==payload);calls++;
 entries[0].name=payload+1;assert(@FN@(7,entries,3)==payload+1);calls++;
 assert(@FN@(9,entries,3)==NULL);calls++;
 assert(strcmp(@FN@(256,entries,3),"Unknown")==0);calls++;
 assert(strcmp(@FN@(7,NULL,0),"Unknown")==0);calls++;
 assert(strcmp(@FN@(7,entries+3,0),"Unknown")==0);calls++;
 @TYPE@ unwritten;assert(strcmp(@FN@(7,&unwritten,0),"Unknown")==0);calls++;
 entries[0].value=UINT32_MAX;assert(@FN@(UINT32_MAX,entries,3)==payload+1);calls++;
 uint_t index=UINT_MAX;size_t length=(size_t)UINT_MAX+1;assert(index<length);index++;assert(index==0 && index<length);
 index=UINT_MAX;assert(!(index<(size_t)UINT_MAX));assert((uint_t)0!=(uint_t)1);
 assert(calls==259*table_count+3*entry_count+8);printf("actual_calls=%u tables=%u entries=%u long_count=%zu wrapped_index=0\n",calls,table_count,entry_count,length);
}
""").replace('@TYPE@',typ).replace('@FN@',fn).replace('@TABLE_ENTRIES@',table_entries))
 model=out/'boundary.c';model.write_text(('#include "core/net.h"\n#include "'+file[:-2]+'.h"\n'+r"""
#include <stdint.h>
_Static_assert(sizeof(uint_t)==4 && (uint_t)-1>0 && sizeof(size_t)==8 && sizeof(((@TYPE@ *)0)->value)==4,"Reviewed index/count/key widths");
/*@ requires length > (uint_t)-1;
 terminates \true; exits \false;
 assigns \result \from indirect:index,indirect:length;
 ensures \result==TRUE;
*/
bool_t proofNameLookupGuard(uint_t index,size_t length){return index<length;}
/*@ requires stored==0 && value==1;
 terminates \true; exits \false;
 assigns \result \from indirect:stored,indirect:value;
 ensures \result==FALSE;
*/
bool_t proofNameLookupCannotMatch(uint_t stored,uint_t value){return stored==value;}
/*@ terminates \true; exits \false;
 assigns \result \from index;
 ensures \result==(index==(uint_t)-1 ? 0 : index+1);
*/
uint_t proofNameLookupStep(uint_t index){return index+1;}
""").replace('@TYPE@',typ))
 extra={pathlib.Path(__file__).resolve(),src,native,run/'why3.conf',profile/'config/net_config.h',h,model};before=v.inputs(extra);v.write_json(out/'inputs-before.json',before)
 a=shlex.split(native.read_text());a.remove('-fsyntax-only');a[-1]=str(h);a+=['-O1','-g','-ffunction-sections','-fdata-sections','-fsanitize=address,undefined','-fno-sanitize-recover=all','-Werror=incompatible-pointer-types','-Wl,--gc-sections','-o',str(out/'control')];v.command_run(a,out,'native-compile');v.command_run([str(out/'control')],out,'native-run')
 a=shlex.split(src.read_text());a[a.index(file)]=str(model);names=['proofNameLookupGuard','proofNameLookupCannotMatch','proofNameLookupStep']
 for flag in ['-wp-fct','-rte-initialized']:a[a.index(flag)+1]=','.join(names)
 a[a.index('-wp-report-json')+1]=str(out/'report.json');a[a.index('-wp-session')+1]=str(out/'session');v.command_run(a,out)
 after=v.inputs(extra);v.write_json(out/'inputs-after.json',after);assert before==after
 g=json.load((out/'report.json').open());assert g and all(x['passed'] for x in g)
 result={'function':fn,'inputs_unchanged':True,'actual_bounded_calls':int(re.search(r'actual_calls=(\d+)',(out/'native-run.log').read_text())[1]),'scalar_goals':g,'large_table_call_executed':False,'scope':'Scalar source-linked facts, no whole-function nontermination certificate. No scalar theorem added as a production assumption.'};v.write_json(out/'result.json',result);results.append(result);print(fn,result['actual_bounded_calls'],'native calls;',len(g),'scalar goals',flush=True)
v.write_json(work/'summary.json',results)
