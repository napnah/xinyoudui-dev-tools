#!/usr/bin/env python3
import subprocess,sys,json,re,hashlib
from pathlib import Path
from validate import validate,LIMIT
from audit_scale import audit
ROOT=Path(__file__).resolve().parents[1]
def check(d):
 name=d.name.split('_',1)[1];data=d/'数据';build=d/'build';maxsize=0;results=[]
 conf=json.loads((data/'conf.json').read_text())
 assert len(conf['s'])==20 and sum(x['p'] for x in conf['s'])==100
 io='block' if name=='blocks' else name
 assert conf['r']=={'r':io+'.in','w':io+'.out'}
 assert conf['c']=={'i':io+'.in','o':io+'.out'}
 pairs=[]
 for j,item in enumerate(conf['s'],1):
  assert item['c']==[str(j)] and item['p']==5
  pairs.append((data/f'{j}.in',data/f'{j}.out',j))
 for p in sorted(data.glob('sample*.in')):pairs.append((p,p.with_suffix('.ans'),0))
 for inp,ans,j in pairs:
  assert inp.exists() and ans.exists();validate(name,inp.read_text(),j)
  if j:audit(name,inp.read_text(),j)
  maxsize=max(maxsize,inp.stat().st_size,ans.stat().st_size);assert maxsize<=LIMIT
  out=build/'actual.out';log=build/'time.log'
  with inp.open('rb') as f,out.open('wb') as g,log.open('wb') as h:
   p=subprocess.run([str(build/name)],stdin=f,stdout=g,stderr=h,timeout=180)
  assert p.returncode==0,(name,inp.name,log.read_text())
  p=subprocess.run([str(ROOT/'工具'/'checker'),str(inp),str(ans),str(out)],capture_output=True)
  assert p.returncode==0,(name,inp.name,p.stderr)
  peak=re.search(r'(\d+)\s+maximum resident set size',log.read_text());results.append({'input':inp.name,'checker_exit':0,'peak_bytes':int(peak[1]) if peak else None})
 inp,ans,_=pairs[0]
 tokens=ans.read_text().split()
 for label,bad in [('wrong',str(int(tokens[0])+1)+' '+' '.join(tokens[1:])),('missing',' '.join(tokens[:-1])),('extra',' '.join(tokens)+' 999')]:
  out=build/'bad.out';out.write_text(bad)
  p=subprocess.run([str(ROOT/'工具'/'checker'),str(inp),str(ans),str(out)],capture_output=True);assert p.returncode==1,(name,label)
 try:validate(name,inp.read_text()+'\n999\n',pairs[0][2])
 except AssertionError:pass
 else:raise AssertionError('validator accepted trailing input')
 (d/'审题'/'比较器与内存.json').write_text(json.dumps({'max_file_bytes':maxsize,'cases':results,'negative_checker_tests':3,'validator_trailing_token_rejected':True},indent=2))
 print(name,len(pairs),'validated; comparator positive/negative checks passed; max bytes',maxsize,flush=True)
if __name__=='__main__':
 for d in sorted(ROOT.glob('T*')):
  if len(sys.argv)==1 or d.name.endswith('_'+sys.argv[1]):check(d)
