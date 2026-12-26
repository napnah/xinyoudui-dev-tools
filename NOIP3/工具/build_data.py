#!/usr/bin/env python3
import sys,random,subprocess,time,re,json,hashlib,math
from pathlib import Path
from reference import solve
from validate import validate,LIMIT
from audit_scale import audit
ROOT=Path(__file__).resolve().parents[1];SEED=20261201;r=random.Random(SEED)
NAMES=['lantern','platter','relief','blocks']
def run(d,text,ref=False):
 exe=d/'build'/('reference' if ref else d.name.split('_',1)[1]);start=time.monotonic()
 p=subprocess.run([str(exe)],input=text,text=True,capture_output=True,timeout=180)
 assert p.returncode==0,p.stderr
 return p.stdout,time.monotonic()-start

def random_case(name):
 if name=='lantern':
  n,m,k=r.randint(1,8),r.randint(1,8),r.randint(1,30);ops=[]
  for _ in range(k):
   t=r.randint(1,2);ops.append(f'{t} {r.randint(1,n if t==1 else m)} {r.randint(0,8)}')
  return f'{n} {m} {k}\n'+'\n'.join(ops)+'\n'
 if name=='platter':return f'{r.randint(1,7)} {r.randint(1,4)} {r.choice([998244353,1000000007,1000000009])}\n'
 if name=='relief':
  n=r.randint(1,8);es={(r.randrange(i),i) for i in range(1,n)}
  for i in range(n):
   for j in range(i+1,n):
    if r.random()<.2:es.add((i,j))
  return f'1\n{n} {len(es)}\n'+''.join(f'{r.randint(1,30)} {r.randint(1,30)}\n' for _ in range(n))+''.join(f'{u+1} {v+1}\n' for u,v in sorted(es))
 n=r.randint(1,9);a=[r.randint(1,15)]
 for i in range(1,n):a.append(r.randint(1,min(30,2*a[-1])))
 return f'1\n{n} 8\n'+ ' '.join(map(str,a))+'\n'+'\n'.join(str(r.randint(1,40)) for _ in range(8))+'\n'

def make(name,j):
 if name=='lantern':
  n,m,k=(5000,5000,5000) if j<=8 else (5000,5000,200000) if j<=12 else (200000,200000,5000) if j<=16 else (200000,200000,200000)
  lines=[f'{n} {m} {k}']
  for t in range(k):
   typ=r.randint(1,2);lines.append(f'{typ} {r.randint(1,n if typ==1 else m)} {r.randint(0,200000)}')
  # End with effective zero overwrites in both directions, without changing k.
  row=r.randint(1,n);col=r.randint(1,m)
  lines[-4:]=[f'1 {row} 200000',f'1 {row} 0',f'2 {col} 199999',f'2 {col} 0']
  return '\n'.join(lines)+'\n'
 if name=='platter':
  n,k=[(8,4),(20,20),(30,30),(60,60),(100,100)][(j-1)//4]
  primes=[998244353,1000000007,1000000009,999999937]
  return f'{n} {k} {primes[(j-1)%4]}\n'
 if name=='relief':
  n=16 if j<=4 else 500 if j<=8 else 5000 if j<=14 else 1000000
  T=4 if j<=4 else 1
  lines=[str(T)];sr=random.Random(SEED+j)
  for group in range(T):
   m=n*(n-1)//2 if j<=4 else n
   trap=j<=4 or j>=17
   if j<=4:m-=1
   lines.append(f'{n} {m}')
   spike=r.randrange(n//2,n); cheap=r.randrange(n//3)
   if j in [11,13,17,18,19,20]:spike=n-1;cheap=0
   for i in range(n):
    b=r.randint(1,20+(j%4)*100)
    a=r.randint(700000000,1000000000)
    if j in [11,13,17,18,20]:a=700000000+i*(300000000//n);b=1
    if j==18:a=1000000000-i*(300000000//n)
    if i==spike:b=r.randint(550000000,650000000);a=1000000000
    if i==cheap:a=1;b=1
    if j in [15,16]:
     a=1000000000;b=1 if i==0 else 1000000000 if i==1 else sr.randint(1,1000000000)
    if j==19 and i!=cheap:a=1000000000;b=sr.randint(550000000,650000000)
    if trap:
     # Vertex 1 is the unique minimum-c trap; vertex n has the useful gain.
     a=sr.randint(700000000,1000000000);b=sr.randint(1,100)
     if i==0:a=b=1
     if i==n-1:a=700000000;b=600000000
    lines.append(f'{a} {b}')
   if j<=4:
    for u in range(1,n+1):
     for v in range(u+1,n+1):
      if (u,v)!=(1,n):lines.append(f'{u} {v}')
   else:
    for i in range(2,n+1):
     parent=i-1 if j%3==0 or j in [11,13,17,18] else i//2 if j%3==1 else r.randrange(1,i)
     if j==19:parent=1
     if j==20:parent=min(i-1,n//2)
     if trap and i==n and parent==1:parent=2
     lines.append(f'{parent} {i}')
    lines.append(f'{3 if trap and j in [19,20] else 2 if trap else 1} {n}')
  return '\n'.join(lines)+'\n'
 lim=300 if j<=4 else 2000 if j<=8 else 30000 if j<=14 else 300000
 n=q=lim;a=[1]
 for i in range(1,n):
  mode=j%4
  if mode==0:x=min(1000000000,2*a[-1]) if i%40<31 else 1
  elif mode==1:x=min(1000000000,2*a[-1]) if a[-1]<500000000 else r.randint(500000000,1000000000)
  elif mode==2:x=min(1000000000,2*a[-1]) if i<31 else max(1,a[-1]-r.randint(0,10000))
  else:x=min(1000000000,2*a[-1]) if a[-1]<500000000 else r.randint(1,1000000000)
  if x==a[-1]==1000000000:x=1
  a.append(x)
 if j in [13,14,19,20]:
  a=[1]
  while a[-1]<500000000:a.append(a[-1]*2)
  cnt=(n-len(a)+1)//2
  for ii in range(cnt):
   x=cnt-1-ii if j in [14,20] else ii
   a.extend([500000000+499999999*x//max(1,cnt-1),1000000000-499999999*x//max(1,cnt-1)])
  a=a[:n]
 ks=[r.randint(1,1000000000) for _ in range(q)];ks[0]=1;ks[-1]=1000000000
 return f'1\n{n} {q}\n'+' '.join(map(str,a))+'\n'+'\n'.join(map(str,ks))+'\n'

def main():
 summary={}
 for idx,name in enumerate(NAMES,1):
  
  if len(sys.argv)>1 and sys.argv[1]!=name:continue
  r.seed(SEED)
  d=ROOT/f'T{idx}_{name}';data=d/'数据';report={'seed':SEED,'random_cases':300,'files':[]}
  for trial in range(300):
   text=random_case(name);validate(name,text);got,_=run(d,text);want=solve(name,text)
   if got.split()!=want.split():
    (d/'build'/'failure.in').write_text(text);raise AssertionError((name,trial,got,want))
  print(name,'300 differential cases passed',flush=True)
  statement=(d/'题面'/f'{name}.md').read_text();samples=re.findall(r'```text\n(.*?)```',statement,re.S)
  # Only paired input/output blocks before the explanation.
  samples=re.findall(r'```text\n(.*?)```',statement.split('## 样例解释')[0],re.S)
  pairs=[(samples[i],samples[i+1]) for i in range(0,len(samples),2)]
  extra=make(name,14 if name!='platter' else 16)
  if name=='platter':extra='59 59 1000000009\n'
  pairs.append((extra,None))
  cases=[(str(j),make(name,j),None,j) for j in range(1,21)]+[(f'sample{i}',x,y,0) for i,(x,y) in enumerate(pairs,1)]
  hashes=set()
  for label,text,expected,point in cases:
   validate(name,text,point)
   if point:audit(name,text,point)
   elif label==f"sample{len(pairs)}":audit(name,text,16 if name=="platter" else 14)
   out,elapsed=run(d,text)
   if expected is not None:assert out.split()==expected.split(),(name,label,'statement')
   if name=='platter':independent,_=run(d,text,True)
   elif name=='relief':
    independent=subprocess.run([str(d/'build/relief_kruskal')],input=text,text=True,capture_output=True,check=True).stdout
   elif name=='blocks':
    cf=subprocess.run([str(d/'build/blocks_cf')],input=text,text=True,capture_output=True,check=True).stdout
    assert out.split()==cf.split(),(name,label,'independent CF budget-event sweep')
    independent=subprocess.run([str(d/'build/blocks_lookup')],input=text,text=True,capture_output=True,check=True).stdout
    vals=list(map(int,text.split()))
    if vals[0]==1:
     nn,qq=vals[1:3];arr=vals[3:3+nn];queries=vals[3+nn:];ids=sorted(set([0,qq-1]+[r.randrange(qq) for _ in range(10)]))
     probe=f'1\n{nn} {len(ids)}\n'+' '.join(map(str,arr))+'\n'+' '.join(str(queries[x]) for x in ids)+'\n'
     scan=subprocess.run([str(d/'build/blocks_scan')],input=probe,text=True,capture_output=True,check=True).stdout.split()
     assert scan==[out.split()[x] for x in ids],(name,label,'independent scan')
   else:independent=solve(name,text)
   assert out.split()==independent.split(),(name,label,'independent')
   inp=data/(label+'.in');ans=data/(label+('.out' if point else '.ans'));inp.write_text(text);ans.write_text(out)
   assert max(inp.stat().st_size,ans.stat().st_size)<=LIMIT
   digest=hashlib.sha256(text.encode()).hexdigest()
   if not point:assert digest not in hashes,'public sample duplicates hidden input'
   else:hashes.add(digest)
   report['files'].append({'input':inp.name,'answer':ans.name,'seconds':elapsed,'bytes':inp.stat().st_size,'sha256':digest})
  # Repeat slowest two standard runs, keeping every measurement.
  for item in sorted(report['files'],key=lambda x:x['seconds'],reverse=True)[:2]:
   times=[item['seconds']]
   for _ in range(2):
    got,t=run(d,(data/item['input']).read_text());assert got.split()==(data/item['answer']).read_text().split();times.append(t)
   item['repeated_seconds']=times;item['seconds']=max(times)
  mx=max(x['seconds'] for x in report['files'])
  # 本地计时只作粗测；保留平台校准后的配置，重造数据后须重新平台验题。
  config_path=data/'conf.json'
  conf=json.loads(config_path.read_text())
  limit=conf['t']/1000
  if limit==int(limit):limit=int(limit)
  report['time_limit']=limit
  report['time_limit_source']='保留既有文件读写配置；新数据版本仍须平台复测'
  (d/'审题'/'本地验证.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
  statement=re.sub(r'时间限制：[^\n]+',f'时间限制：{limit} 秒',statement)
  if '## 公开样例文件' not in statement:
   links='## 公开样例文件\n\n'+''.join(f'- 样例 {i}：[输入](../数据/sample{i}.in)、[输出](../数据/sample{i}.ans)。\n' for i in range(1,len(pairs)+1))+'\n'
   statement=statement.replace('## 原题链接',links+'## 原题链接')
  (d/'题面'/f'{name}.md').write_text(statement)
  summary[name]={'max_seconds':mx,'limit':limit,'count':len(cases)}
  print(name,summary[name],flush=True)
 (ROOT/'工具'/'summary.json').write_text(json.dumps(summary,indent=2))
if __name__=='__main__':main()
