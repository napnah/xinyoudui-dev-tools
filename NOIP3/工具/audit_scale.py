# -*- coding: utf-8 -*-
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def audit(name,text,point):
 it=iter(map(int,text.split()));get=lambda:next(it);records=[]
 def size(field,x,U):
  assert 20*x>=19*U and x<=U,(name,point,field,x,U)
  records.append({'field':field,'value':x,'upper':U,'passed':True})
 def span(field,vals,lo,hi):
  # E[range] <= hi-lo, so half the full domain width is a stronger requirement.
  mn=mx=None;count=0
  for x in vals:mn=x if mn is None else min(mn,x);mx=x if mx is None else max(mx,x);count+=1
  required=(hi-lo)/2 if count>=2 else 0
  assert count and mx-mn>=required,(name,point,field,mn,mx,required)
  records.append({'field':field,'count':count,'min':mn,'max':mx,'range':mx-mn,'sufficient_threshold':required,'passed':True})
 if name=='lantern':
  n,m,k=get(),get(),get();U=5000 if point<=12 else 200000;W=5000 if point<=8 or 13<=point<=16 else 200000
  for f,x,u in [('n',n,U),('m',m,U),('k',k,W)]:size(f,x,u)
  colors=[];rows=[];cols=[]
  for _ in range(k):t,a,x=get(),get(),get();colors.append(x);(rows if t==1 else cols).append(a)
  span('color',colors,0,200000);span('row index',rows,1,n);span('column index',cols,1,m)
 elif name=='platter':
  n,k,p=get(),get(),get();a,b=[(8,4),(20,20),(30,30),(60,60),(100,100)][(point-1)//4]
  size('n',n,a);size('k',k,b);size('p',p,1000000009)
 else:
  T=get();N=Q=0
  for group in range(T):
   n,q=get(),get();N+=n;Q+=q
   if name=='blocks':
    U=300 if point<=4 else 2000 if point<=8 else 30000 if point<=14 else 300000
    size('n',n,U);size('q',q,U);span('a',[get() for _ in range(n)],1,10**9);span('budget',[get() for _ in range(q)],1,10**9)
   else:
    U=16 if point<=4 else 500 if point<=8 else 5000 if point<=14 else 10**6
    size('n',n,U);size('m',q,n*(n-1)//2 if point<=4 else U)
    aa=[];bb=[]
    for _ in range(n):aa.append(get());bb.append(get())
    if point not in [15,16]:span('a',aa,1,10**9)
    else:records.append({'field':'a','exception':'special property A forces equality'})
    span('b',bb,1,10**9)
    for _ in range(q):get();get()
  if name=='relief':size('sum n',N,64 if point<=4 else U);size('sum m',Q,480 if point<=4 else U)
  else:size('sum n',N,U);size('sum q',Q,U)
  records.append({'field':'T','exception':'T=4 in relief first tier to reach sum n=64; otherwise T=1 to reach per-case and file total bounds simultaneously'})
 return records
if __name__=='__main__':
 for d in sorted(ROOT.glob('T*')):
  name=d.name.split('_')[1];result={}
  for j in range(1,21):result[str(j)]=audit(name,(d/'数据'/f'{j}.in').read_text(),j)
  samples=sorted((d/'数据').glob('sample*.in'));result[samples[-1].stem]=audit(name,samples[-1].read_text(),16 if name=='platter' else 14)
  result['exceptions']={'statement_samples':[x.name for x in samples[:-1]],'reason':'Original explanatory/boundary samples explicitly exempt; supplemental large sample audited.','stress':'Small independent correctness cases explicitly exempt.','structural_fields':'Graph endpoints and operation type are constrained structural/categorical fields; their construction follows connectivity and operation coverage, not independent uniform-value sampling.'}
  (d/'审题/规模与极差.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(name,'scale and spread passed',flush=True)
