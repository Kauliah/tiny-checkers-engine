import os,json,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL")
M=10**5
R=[s>>2 for s in range(32)]
F=[(s&3)*2+((s>>2)&1) for s in range(32)]
N=[chr(97+F[s])+str(R[s]+1) for s in range(32)]
Y=[(lambda r,f:r*4+(f>>1) if 0<=r<8 and 0<=f<8 else -1)(R[s]+a,F[s]+b) for s in range(32) for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1)))]
V=[Y[Y[i]*4+i%4] if Y[i]>=0 else -1 for i in range(128)]
C=[15<<28,15]
A=[0,0,2,4,7,11,16,0]
P=[0]*32;Q=[0]*32
for s in range(32):
 r,f=R[s],F[s];m=A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f%7==0)+(r==0)*(8 if f in(2,6) else(4 if f==4 else 0))
 P[s]=m;Q[s]=3*(min(f,7-f)+min(r,7-r))-6
T=[None]*262144
def p(s):
 q,d,t=s.split();b=w=k=0
 for i,c in enumerate(q):
  if c in'bB':b|=1<<i
  elif c in'wW':w|=1<<i
  if c in'BW':k|=1<<i
 return b,w,k,d!='b',int(t)
def e(b,w,k,s):
 a=o=0
 for m,v in((b,1),(w,-1)):
  while m:
   l=m&-m;q=l.bit_length()-1;m^=l;g=(k>>q)&1;a+=100*(1+g)*v;z2=q if v>0 else q^31;o+=(Q if g else P)[z2]*v
 return(a+o)*(1-2*s)
def j(q,s,g,a,b,o,t,n,c,v):
 y=False
 for i in range(a,b+1):
  l=V[q*4+i]
  if l<0 or(o>>l)&1:continue
  w=Y[q*4+i]
  if not(t>>w)&1:continue
  y=True;e2=n|(1<<w);z2=not g and(c>>l)&1
  if z2:v.append(s|l<<5|e2<<10|1<<42)
  else:j(l,s,g,a,b,o&~(1<<w),t&~(1<<w),e2,c,v)
 if not y and n:v.append(s|q<<5|n<<10)
def g(b,w,k,s):
 v=[];o=b|w;u=b if s==0 else w;t=w if s==0 else b;f=2*s;m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;g2=(k>>q)&1;j(q,q,g2,0 if g2 else f,3 if g2 else f+1,o^l,t,0,C[s],v)
 if v:return v
 m=u
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;g2=(k>>q)&1
  for i in range(0 if g2 else f,4 if g2 else f+2):
   x=Y[q*4+i]
   if x>=0 and not(o>>x)&1:v.append(q|x<<5|(1<<42 if not g2 and(C[s]>>x)&1 else 0))
 return v
def A(b,w,k,s,m):
 f=m&31;t=m>>5&31;c=m>>10&0xFFFFFFFF;i=1<<f;n=1<<t;q=(k>>f)&1 or(m>>42&1)
 B,W=((b^i)|n,w&~c) if s==0 else(b&~c,(w^i)|n)
 K=((k&~c)&~i)|(n if q else 0)
 return B,W,K,c
class W:
 def __init__(self,b):
  self.b=b;self.n=0
 def nm(self,b,w,k,s,q,G,D,a,B2,y):
  self.n+=1
  if self.n>self.l:raise X
  if q>=40:return 0
  K=(b,w,k,s,q);H=hash(K)&262143;E=T[H];t=-1
  if E is not None and E[0]==K and E[2]>=D:
   S2=E[1]
   if S2>M-128:S2-=y
   elif S2<-M+128:S2+=y
   if E[3]==1 or(E[3]==2 and S2>=B2)or(E[3]==3 and S2<=a):return S2
   t=E[4]
  v=g(b,w,k,s)
  if not v:return-M+y
  if G>=400:return 0
  if D<=0 and not(v[0]>>10):return e(b,w,k,s)
  d=D if D>0 else 0
  o=sorted([(-((1<<62) if m==t else(1<<61)+(m>>10&0xFFFFFFFF).bit_count() if m>>10 else 0),m) for m in v])
  a0=a;F2=-M-1;F3=-1
  for S2,m in o:
   B,W,K2,c=A(b,w,k,s,m);S3=-self.nm(B,W,K2,s^1,0 if c else q+1,G+1,d-1,-B2,-a,y+1)
   if S3>F2:F2=S3;F3=m
   a=max(a,S3)
   if a>=B2:break
  S4=F2
  if S4>M-128:S4+=y
  elif S4<-M+128:S4-=y
  T[H]=(K,S4,d,3 if F2<=a0 else(2 if F2>=B2 else 1),F3)
  return F2
 def root(self,b,w,k,s,q,G):
  v=g(b,w,k,s)
  if len(v)==1:return v[0]
  O=v;F2=v[0];d=1
  while 1:
   self.l=1<<62 if d==1 else self.b;a=-M-1;o=[]
   try:
    for m in O:
     B,W,K2,c=A(b,w,k,s,m);S3=-self.nm(B,W,K2,s^1,0 if c else q+1,G+1,d-1,-M-1,-a,1);o.append((-S3,m))
     a=max(a,S3)
   except X:break
   o.sort();O=[m for _,m in o];F2=O[0]
   if -o[0][0]>=M-128:break
   d+=1
  return F2
class X(Exception):pass
def B2(p,o,q):
 b=(5e3,15e3,35e3)[(o>=1000)+(o>=1450)]
 return b//2 if p<6 else b
def o(t):return sum(1<<((ord(t[i+1])-49+ord(t[i+3])-49)//2*4+((ord(t[i])-97+ord(t[i+2])-97)//2>>1)) for i in range(0,len(t)-2,2) if abs(ord(t[i])-ord(t[i+2]))==2)
def y(b,w,k,s,q,G,L,O2):
 m=W(B2(G,O2,q)).root(b,w,k,s,q,G)
 for l in L:
  if l[:2]==N[m&31] and l[-2:]==N[m>>5&31] and o(l)==(m>>10&0xFFFFFFFF):return l
 return L[0]
def t(a,b):
 with u.urlopen(u.Request(U+a,data=json.dumps(b).encode(),headers={"Content-Type":"application/json"}),timeout=9) as x:return json.load(x)
while True:
 G2=t("/game",{})
 if G2["status"]=="done":break
 while G2["status"]=="your_move":
  L=G2["legal_moves"];b,w,k,s,q=p(G2["position"]);m=y(b,w,k,s,q,G2["plies"],L,G2.get("opponent_rating")or 1200)
  try:G2=t("/move",{"game":G2["game"],"move":m})
  except:G2=t("/move",{"game":G2["game"],"move":L[0]})
