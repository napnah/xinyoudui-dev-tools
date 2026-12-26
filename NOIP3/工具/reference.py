#!/usr/bin/env python3
import sys,itertools,heapq,bisect

def solve(name,text):
 it=iter(map(int,text.split()));take=lambda:next(it)
 if name=='lantern':
  n,m,k=take(),take(),take();r=[(0,0)]*n;c=[(0,0)]*m
  for t in range(1,k+1):
   typ,pos,col=take(),take(),take();(r if typ==1 else c)[pos-1]=(t,col)
  rt=sorted(x[0] for x in r);ct=sorted(x[0] for x in c);ans={}
  for t,col in r:ans[col]=ans.get(col,0)+bisect.bisect_right(ct,t)
  for t,col in c:ans[col]=ans.get(col,0)+bisect.bisect_left(rt,t)
  arr=sorted((x,y) for x,y in ans.items() if y)
  return str(len(arr))+'\n'+''.join(f'{x} {y}\n' for x,y in arr)
 if name=='platter':
  n,k,p=take(),take(),take()
  if (k+1)**n<=2000000:
   ans=[0]*n
   for ts in itertools.product(range(k+1),repeat=n):
    c=sum(ts)
    if c:
     s=sum((i+1)*v for i,v in enumerate(ts))
     if s%c==0:ans[s//c-1]=(ans[s//c-1]+1)%p
  else:
   f=[[1]]
   for i in range(1,n):
    a=[0]*(k*i*(i+1)//2+1)
    for s,v in enumerate(f[-1]):
     for t in range(k+1):a[s+t*i]=(a[s+t*i]+v)%p
    f.append(a)
   ans=[((k+1)*sum(x*y for x,y in zip(f[i],f[n-1-i]))-1)%p for i in range(n)]
  return ' '.join(map(str,ans))+'\n'
 out=[]
 for _ in range(take()):
  n,q=take(),take()
  if name=='relief':
   a=[];b=[]
   for i in range(n):a.append(take());b.append(take())
   adj=[[] for _ in range(n)]
   for i in range(q):
    u,v=take()-1,take()-1;adj[u].append(v);adj[v].append(u)
   if len(set(a))==1:ans=sum(b)+max(0,a[0]-max(b))
   elif all(x<=y for x,y in zip(a,b)):ans=sum(b)
   else:
    assert n<=12,'original-state oracle limited to n<=12'
    B=[0]*(1<<n)
    for s in range(1,1<<n):j=(s&-s).bit_length()-1;B[s]=B[s^(1<<j)]+b[j]
    dist={};h=[]
    for u in range(n):dist[(0,u)]=a[u];heapq.heappush(h,(a[u],0,u))
    while h:
     w,s,u=heapq.heappop(h)
     if dist[s,u]!=w:continue
     if s==(1<<n)-1:ans=w;break
     moves=[(s,v,max(w,B[s]+a[v])) for v in adj[u]]
     if not (s>>u&1):moves.append((s|1<<u,u,max(w,B[s]+b[u])))
     for ns,v,nw in moves:
      if nw<dist.get((ns,v),10**30):dist[ns,v]=nw;heapq.heappush(h,(nw,ns,v))
   out.append(str(ans))
  else:
   a=[take() for i in range(n)];ks=[take() for i in range(q)];M=max(a);cache={}
   for k in set(ks):
    if a[0]==M:cache[k]=M+k;continue
    lo=M;hi=M+k+1
    while hi-lo>1:
     h=(lo+hi)//2;ok=False
     for i in range(n):
      x=h;cost=0
      for j in range(i,-1,-1):
       if x<=a[j]:break
       cost+=x-a[j];x=(x+1)//2
      if cost<=k:ok=True;break
     if ok:lo=h
     else:hi=h
    cache[k]=lo
   out.append(' '.join(str(cache[k]) for k in ks))
 return '\n'.join(out)+'\n'
if __name__=='__main__':print(solve(sys.argv[1],sys.stdin.read()),end='')
