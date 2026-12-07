import json as J,os,urllib.request as u
from array import array as A
U=os.environ["MAKEFUN_ENV_URL"]
M=10**5;N=2**20
def X(q,d,k):
 r=q//4;f=q%4*2+r%2
 a=1-d//2*2;b=d%2*2-1;r,f=r+a*k,f+b*k
 return r*4+(f>>1)if 0<=r<8 and 0<=f<8 else-1
S,T=[[[X(s,d,k)for d in range(4)]for s in range(32)]for k in(1,2)]
def W(i):r=i//4;return chr(97+i%4*2+r%2)+str(r+1)
pp=[ord(c)-65 for c in'AJFJBBBACGGDFIIEHLLIMPPLQRRRBBBAAGJDEKHBCILFGMJDDJMGFLICBHKEDJGA']
class E:
 def __init__(s,n):
  s.N=n;s.n=s.a=s.l=0
  s.K,s.D,s.C,s.F,s.V=[A(t,[v])*N for t,v in zip('Qbib',[0,-1,0,0])]+[[0]*N]
  s.L=[[0,0]for _ in range(64)];s.H={}
  s.b=s.w=s.k=s.y=0;s.t=[]
 def p(s,x):
  a,b,c=x.split();d=e=f=0
  for i,h in enumerate(a):
   if h in'bB':d|=1<<i
   if h in'wW':e|=1<<i
   if h in'BW':f|=1<<i
  return d,e,f,0 if b=='b'else 1,int(c)
 def G(s,b,w,k,y):
  u=(b,w)[y];t=b^w^u;o=b|w;c=15<<28*(1-y)
  z=2*y;x=z+1;m=[];v=u
  while v:
   l=v&-v;q=l.bit_length()-1;v^=l
   n=(k>>q)&1;f,l0=(0,3)if n else(z,x)
   s.j(q,q,n,f,l0,o^(1<<q),t,0,c,m,W(q))
  if m:return m
  v=u
  while v:
   l=v&-v;q=l.bit_length()-1;v^=l
   n=(k>>q)&1;f,l0=(0,3)if n else(z,x)
   for d in range(f,l0+1):
    e=S[q][d]
    if e>=0 and not(o>>e)&1:m.append((q,e,0,not n and(c>>e)&1,W(q)+W(e)))
  return m
 def j(s,a,q,n,f,l,o,t,x,c,m,w):
  y=0
  for d in range(f,l+1):
   e=T[q][d]
   if e<0 or(o>>e)&1:continue
   i=S[q][d]
   if not(t>>i)&1:continue
   y=1;z=x|(1<<i)
   if not n and(c>>e)&1:m.append((a,e,z,1,w+W(e)))
   else:s.j(a,e,n,f,l,o^(1<<i),t^(1<<i),z,c,m,w+W(e))
  if not y and x:m.append((a,q,x,0,w))
 def e(s):
  b,w,k,y=s.b,s.w,s.k,s.y;m=p=0;v=b
  while v:
   l=v&-v;q=l.bit_length()-1;v^=l;z=(k>>q)&1
   m+=100+30*z;p+=pp[q+32]-6 if z else pp[q]-1
  v=w
  while v:
   l=v&-v;q=l.bit_length()-1;v^=l;z=(k>>q)&1
   m-=100+30*z;p-=pp[31-q+32]-6 if z else pp[31-q]-1
  o=(b|w).bit_count()
  return(m+p+m*(24-o)//96)*(1-y*2)
 def m(s,v):
  f,t,c,r,_=v;b,w,k,y=s.b,s.w,s.k,s.y
  F,T=1<<f,1<<t;n=(k>>f)&1;d=k&c
  if y==0:b=(b^F)|T;w&=~c
  else:w=(w^F)|T;b&=~c
  k=(k&~c&~F)|(T if(r or n)else 0)
  s.t.append((f,t,c,d,n,y));s.b,s.w,s.k,s.y=b,w,k,1-y
 def u(s):
  f,t,c,d,n,y=s.t.pop();b,w,k=s.b,s.w,s.k
  F,T=1<<f,1<<t;k&=~T
  if y==0:b=(b&~T)|F;w|=c
  else:w=(w&~T)|F;b|=c
  k|=d
  if n:k|=F
  s.b,s.w,s.k,s.y=b,w,k,y
 def s(s,d,a,B,p,q):
  s.n+=1
  if s.l and s.n>=s.l:s.a=1;return 0
  if q>=40:return 0
  b,w,k,y=s.b,s.w,s.k,s.y
  v=s.G(b,w,k,y)
  if not v:return-M+p
  C=v[0][2]!=0
  if d<=0 and not C:return s.e()
  if d<0:d=0
  h=(b*0x7F4A7C15^w*0x27D4EB4F^k*0x9E3779F9^y^q)%2**64
  o=h&(N-1);t=0
  if s.K[o]==h and s.D[o]>=d:
   z,F=s.C[o],s.F[o]
   if F==0 or(F==1 and z>=B)or(F==2 and z<=a):return z
   t=s.V[o]
  L=s.L;H=s.H;r=[]
  for m in v:
   z=0
   if m==t:z-=M
   if m[2]:
    c=m[2];e=0
    while c:
     l=c&-c;g=l.bit_length()-1;c^=l
     e+=100+30*((k>>g)&1)
    z-=e*10
   elif m in L[p]:z-=5000-1000*L[p].index(m)
   z-=H.get((y,m[0],m[1]),0)
   r.append((z,m))
  r.sort(key=lambda x:x[0])
  A0=a;W=-M-1;Wm=r[0][1]
  for _,m in r:
   K=(y,m[0],m[1]);s.m(m)
   z=-s.s(d-1,-B,-a,p+1,0 if m[2]else q+1)
   s.u()
   if s.a:return 0
   if z>W:W,Wm=z,m
   if z>a:a=z
   if a>=B:
    if not m[2] and not m[3]:
     if L[p][0]!=m:L[p][1]=L[p][0];L[p][0]=m
     H[K]=H.get(K,0)+d*d+1
    break
  F=2 if W<=A0 else(1 if W>=B else 0)
  s.K[o],s.D[o],s.C[o],s.F[o],s.V[o]=h,d,W,F,Wm
  return W
 def R(s,t,q):
  b,w,k,y=t[:4];s.b,s.w,s.k,s.y=b,w,k,y;s.t=[]
  v=s.G(b,w,k,y)
  if len(v)==1:return v[0]
  o=v;W=v[0]
  for d in range(1,13):
   s.l=s.N;s.n=0;s.a=0;a=-M-1;r=[]
   for m in o:
    s.m(m)
    z=-s.s(d-1,-M-1,-a,1,0 if m[2]else q+1)
    s.u()
    if s.a:break
    r.append((z,m))
    if z>a:a=z
   if s.a:break
   r.sort(key=lambda x:-x[0]);o=[m for _,m in r];W=r[0][1]
   if r[0][0]>=M-200:break
  return W
def P(p,b):return J.load(u.urlopen(u.Request(U+p,data=J.dumps(b).encode())))
e=E(int(os.getenv("NODES",3000)))
while(g:=P("/game",{}))["status"]!="done":
 while g["status"]=="your_move":
  t=e.p(g["position"]);v=e.R(t,t[4])
  g=P("/move",{"game":g["game"],"move":v[4]})
