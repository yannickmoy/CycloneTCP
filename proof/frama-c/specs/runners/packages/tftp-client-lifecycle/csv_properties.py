"""Lossless reader for Frama-C's seven-column, unquoted multiline report TSV."""
import hashlib
HEADER=['directory','file','line','function','property kind','status','property']
def read_report(path):
 raw=path.read_bytes();text=raw.decode('utf-8');lines=text.splitlines(keepends=True)
 assert lines and lines[0]=='\t'.join(HEADER)+'\n'
 rows=[];continuations=0
 for line in lines[1:]:
  assert line.endswith('\n'),'unexpected unterminated physical CSV line'
  line=line[:-1]
  if '\t'in line:
   parts=line.split('\t');assert len(parts)==7 and (parts[2].isdigit()or parts[2]=='') and parts[5],repr(line)
   rows.append(dict(zip(HEADER,parts)))
  else:
   assert rows,'orphan property continuation';rows[-1]['property']+='\n'+line;continuations+=1
 reconstructed='\t'.join(HEADER)+'\n'+''.join('\t'.join(row[k]for k in HEADER)+'\n'for row in rows)
 assert reconstructed==text,'CSV reconstruction lost bytes'
 return rows,{'raw_sha256':hashlib.sha256(raw).hexdigest(),'rows':len(rows),'continuation_lines':continuations,'multiline_properties':sum('\n'in x['property']for x in rows),'reconstructs_full_bytes':True,'columns':HEADER}
