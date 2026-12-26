import sys,math
from pathlib import Path
LIMIT=134217728
def validate(name,text,point=0):
 a=list(map(int,text.split()));pos=0
 def get():
  nonlocal pos
  assert pos<len(a),'missing token';x=a[pos];pos+=1;return x
 if name=='lantern':
  n,m,k=get(),get(),get();assert 1<=min(n,m,k) and max(n,m,k)<=200000
  if 1<=point<=8:assert max(n,m,k)<=5000
  if 9<=point<=12:assert max(n,m)<=5000
  if 13<=point<=16:assert k<=5000
  for _ in range(k):
   t,u,x=get(),get(),get();assert t in [1,2] and 1<=u<=(n if t==1 else m) and 0<=x<=200000
 elif name=='platter':
  n,k,p=get(),get(),get();assert 1<=n<=100 and 1<=k<=100 and 10**8<=p<=10**9+9
  assert all(p%d for d in range(2,math.isqrt(p)+1))
  if point:
   lim=[(8,4),(20,20),(30,30),(60,60),(100,100)][(point-1)//4];assert n<=lim[0] and k<=lim[1]
 else:
  T=get();assert 1<=T<=10000;N=Q=0
  for _ in range(T):
   n,q=get(),get();N+=n;Q+=q
   if name=='blocks':
    assert 1<=n<=300000 and 1<=q<=300000
    vals=[get() for i in range(n)];ks=[get() for i in range(q)]
    assert all(1<=x<=10**9 for x in vals+ks)
    assert all(y<=2*x for x,y in zip(vals,vals[1:]))
   else:
    assert 1<=n<=10**6 and n-1<=q<=10**6
    ab=[(get(),get()) for i in range(n)];assert all(1<=x<=10**9 and 1<=y<=10**9 for x,y in ab)
    if 1<=point<=4:assert n<=16
    if point in [15,16]:assert len(set(x for x,y in ab))==1
    p=list(range(n))
    def find(x):
     while p[x]!=x:p[x]=p[p[x]];x=p[x]
     return x
    es=set()
    for i in range(q):
     u,v=get(),get();assert 1<=u<v<=n and (u,v) not in es;es.add((u,v));p[find(u-1)]=find(v-1)
    assert all(find(i)==find(0) for i in range(n))
  if name=='blocks':
   lim=300 if 1<=point<=4 else 2000 if 5<=point<=8 else 30000 if 9<=point<=14 else 300000
   assert N<=lim and Q<=lim
  else:
   lim=64 if 1<=point<=4 else 500 if 5<=point<=8 else 5000 if 9<=point<=14 else 10**6
   assert N<=lim and Q<=(480 if 1<=point<=4 else lim)
 assert pos==len(a),'extra token'
if __name__=='__main__':
 p=Path(sys.argv[2]);assert p.stat().st_size<=LIMIT;validate(sys.argv[1],p.read_text(),int(sys.argv[3]) if len(sys.argv)>3 else 0);print('OK')
