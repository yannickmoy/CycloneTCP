import re,json,pathlib

def rows(p):
 lines=p.read_text().splitlines();header=['directory','file','line','function','property kind','status','property'];assert lines[0].split('\t')==header;out=[]
 for line in lines[1:]:
  cells=line.split('\t')
  if len(cells)==7:out.append(dict(zip(header,cells)))
  else:
   assert len(cells)==1 and out,(p,line)
   recognized=out[-1]['property kind'] in ['complete behaviors','disjoint behaviors'] and re.fullmatch(r' [A-Za-z_][A-Za-z_0-9]*(?:, [A-Za-z_][A-Za-z_0-9]*)*',line)
   if not recognized:
    row=out[-1];key=[row['file'],row['line'],row['function'],row['property kind'],row['property'],line];assert key in json.loads((pathlib.Path(__file__).parent/'csv-continuations.json').read_text()),(p,line)
   out[-1]['property']+='\n'+line
 assert out and '\n'.join(['\t'.join(header)]+['\t'.join(x[k] for k in header) for x in out])+'\n'==p.read_text();return out

def norm(x,pairs):
 if isinstance(x,str):
  for a,b in sorted(pairs,key=lambda p:len(p[0]),reverse=True):x=x.replace(a,b)
  return x
 if isinstance(x,list):return [norm(v,pairs) for v in x]
 if isinstance(x,dict):return {norm(k,pairs):norm(v,pairs) for k,v in x.items()}
 return x
