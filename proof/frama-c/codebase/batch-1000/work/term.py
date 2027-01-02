"""term.py SECONDS [FILE:FUNCTION...]: termination of every function by WP, three at a time, resumable -> runs/term.json.
Works on <file>__term.c, the annotated text plus "terminates \\true" for each function that does not state it: without the clause WP makes no goal."""
import csv,hashlib,json,os,re,sys,time
from concurrent.futures import ThreadPoolExecutor
os.environ['KIND']='term-'; os.environ['WPX']='-wp-prop=@terminates,@variant,@decreases -wp-no-rte'
import wp,ann
S=wp.S; B=S/'runs/term.json'; D=json.loads(B.read_text()) if B.exists() else {}; end=time.time()+float(sys.argv[1]); only=set(sys.argv[2:]); J=[]
def mask(t): return re.sub(r'/\*.*?\*/|//[^\n]*',lambda x:re.sub(r'[^\n]',' ',x[0]),t,flags=re.S)
for f in list(wp.P):
    if 'ids' not in wp.P[f]: continue
    wp.prep(f)
    b=(S/'view/CycloneTCP'/f).read_bytes(); h=hashlib.sha256(b).hexdigest(); t=b.decode('latin-1'); m=mask(t); ins=[]
    for n in wp.funcs(f):
        a,j,k=ann.definition(t,m,n); c=t[:a].rstrip(); con=c[c.rfind('/*@'):] if c.endswith('*/') and c.rfind('/*@')>c.rfind('/*',0,c.rfind('/*@')+1)-1 and c.rfind('/*@')==c.rfind('/*') else ''
        if 'terminates' not in con: ins.append((len(c)-len(con) if con else a,'/*@ terminates \\true; */ '+' '.join(m[a:j].split())+';\n'))
    for p,x in sorted(ins,reverse=True): t=t[:p]+x+t[p:]
    g=f[:-2]+'__term.c'; (S/'view/CycloneTCP'/g).write_bytes(t.encode('latin-1')); wp.P[g]=wp.P[f]; added={x.split('(')[0].split()[-1].lstrip('*') for _,x in ins}
    t=re.sub(r'^([ \t]*)((?:error = )?interface->(?:phyDriver|switchDriver)->(\w+)\()',lambda x:x[1]+'/*@ calls proofPhy'+('Init' if x[3]=='init' else 'Void')+'; */ '+x[2],t,flags=re.M); (S/'view/CycloneTCP'/g).write_bytes(t.encode('latin-1'))
    J+=[(f,g,n,h) for n in wp.funcs(f) if D.get(f'{f}:{n}',{}).get('sha')!=h and (not only or f'{f}:{n}' in only)]
def go(j):
    f,g,n,h=j
    if time.time()>end: return
    inc=next((x for x in (f.replace('/','__')[:-2]+'.h',f.split('/')[0]+'.h') if (S/'model'/x).exists()),'')+' term_libc.h'; wp.P[g]['inc']=inc
    _,ok,head,r=wp.one(g,n,'1',150,None,{}); d=S/'runs'/head.split()[-1]; L=[]
    if (d/'props.tsv').exists(): L=[x for x in csv.reader(open(d/'props.tsv',errors='replace'),delimiter='\t') if len(x)>6 and x[3]==n and ('termination' in x[4] or 'variant' in x[4] and 'in' != x[4][:2])]
    gs=json.loads((d/'wp.json').read_text()) if (d/'wp.json').exists() else []
    D[f'{f}:{n}']=dict(sha=h,assumed=AS.get(f,[]),missing=sorted(set(re.findall(r'Missing terminates clause on call to (\w+)',(d/'log').read_text(errors='replace')))),run=d.name,goals=len(gs),proved=sum(bool(x['passed']) for x in gs),open=[x['goal'].split(n+'_')[-1] for x in gs if not x['passed']],finished='exit limit' not in head,status=sorted({x[5] for x in L}),calls=any("Missing 'calls'" in x for x in r),err=[x for x in r if '|' in x][:3])
    B.write_text(json.dumps(D))
AS={}; import subprocess
def scan(x):    # callees outside the file without a termination clause: assumed to return, and listed
    f,g=x; a=wp.cmd(g)+['-wp','-wp-prop=@terminates','-wp-prover','none','-wp-fct',','.join(wp.funcs(f))]
    try: o=subprocess.run(a,cwd=S/'view/CycloneTCP',capture_output=True,text=True,timeout=150).stdout
    except subprocess.TimeoutExpired: print('scan limit',f,flush=True); return
    AS[f]=sorted(set(re.findall(r'Missing terminates clause on call to (\w+)',o)))
    with open(S/'view/CycloneTCP'/g,'a',encoding='latin-1') as h: h.write(''.join(f'/*@ terminates \\true; */ __typeof__({n}) {n};\n' for n in AS[f] if '_va_' not in n))
for f,g,_,_ in J: wp.P[g]['inc']=next((x for x in (f.replace('/','__')[:-2]+'.h',f.split('/')[0]+'.h') if (S/'model'/x).exists()),'')+' term_libc.h'
with ThreadPoolExecutor(3) as p: list(p.map(scan,dict.fromkeys((f,g) for f,g,_,_ in J)))
with ThreadPoolExecutor(3) as p: list(p.map(go,J))
print('left',sum(1 for f,g,n,h in J if D.get(f'{f}:{n}',{}).get('sha')!=h))
