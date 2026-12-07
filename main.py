import json,os,sys,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL")or""
W="abcdefgh"
P=[[-1]*4 for _ in range(32)]
Q=[[-1]*4 for _ in range(32)]
Y=[-1]*1024
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=r+(1 if d<2 else -1);b=f+(-1 if d%2==0 else 1)
  if 0<=a<8 and 0<=b<8:P[q][d]=a*4+(b>>1)
  a=r+(2 if d<2 else -2);b=f+(-2 if d%2==0 else 2)
  if 0<=a<8 and 0<=b<8:Q[q][d]=a*4+(b>>1);Y[q*32+Q[q][d]]=P[q][d]
Z=[[(q*5+k+1)*2654435761&((1<<64)-1) for k in range(5)] for q in range(32)]
ZS=2654435761
V=[6,3,1,4,7,11,16,0]
TT={};KIL={};NOD=[0];CAP=15000
class AB(Exception):pass
def D(p,s):return range(4) if abs(p)==2 else (range(2) if s>0 else range(2,4))
def E(b,s,q,t,o):
 p=b[q]
 for d in D(p,s):
  m=P[q][d];u=Q[q][d]
  if m>=0 and u>=0 and b[m]*s<0 and b[u]==0:
   v=b[m];b[m]=0;b[q]=0;b[u]=p
   if abs(p)==1 and ((s>0 and u>=28) or (s<0 and u<4)):o.append(t+(u,));b[u]=0;b[q]=p;b[m]=v;continue
   n=len(o);E(b,s,u,t+(u,),o)
   if len(o)==n:o.append(t+(u,))
   b[u]=0;b[q]=p;b[m]=v
def F(b,s):
 c=[]
 for q in range(32):
  if b[q]*s>0:E(b,s,q,(q,),c)
 if c:return c
 m=[]
 for q in range(32):
  p=b[q]
  if p*s<=0:continue
  for d in D(p,s):
   t=P[q][d]
   if t>=0 and b[t]==0:m.append((q,t))
 return m
def H(b,s):
 t=0;n=0
 for q in range(32):
  p=b[q]
  if not p:continue
  n+=1;r=q>>2;f=(q&3)*2+(r&1);w=r if p>0 else 7-r
  v=100+V[w]+min(f,7-f) if abs(p)==1 else 130+max(0,6-abs(w-3)-abs(f-3))
  t+=v if p>0 else -v
 if n<=8 and t:t+=(8-n)*4*(t>0 or -1)
 return t*s
def I(b,t):
 p=b[t[0]];b[t[0]]=0;g=[];h=Z[t[0]][p+2]
 for i in range(len(t)-1):
  a=t[i];c=t[i+1];m=Y[a*32+c]
  if m>=0 and b[m]:q=b[m];g.append((m,q));h^=Z[m][q+2];b[m]=0
 n=2 if p==1 and t[-1]>=28 else -2 if p==-1 and t[-1]<4 else p
 b[t[-1]]=n;h^=Z[t[-1]][n+2]^ZS
 return g,p,h
def J(b,t,g,p):
 b[t[-1]]=0
 for m,q in g:b[m]=q
 b[t[0]]=p
def K(b,s,m,w,pl):
 def c(x):
  if x==w:return 10**9
  v=0
  for i in range(len(x)-1):
   y=Y[x[i]*32+x[i+1]]
   if y>=0 and b[y]:v+=(100 if abs(b[y])==1 else 130)*10
  p=b[x[0]]
  if abs(p)==1 and ((s>0 and x[-1]>=28) or (s<0 and x[-1]<4)):v+=500
  if x in KIL.get(pl,()):v+=400
  return v
 return sorted(m,key=c,reverse=True)
def L(b,s,h,d,al,be,pl):
 NOD[0]+=1
 if NOD[0]>CAP:raise AB
 if d<=0:
  v=H(b,s)
  if v>=be:return v
  if v>al:al=v
  m=F(b,s)
  if not m or not(len(m[0])>2 or abs((m[0][1]>>2)-(m[0][0]>>2))==2):return al
  for x in K(b,s,m,None,pl):
   g,p,dh=I(b,x);v=-L(b,-s,h^dh,d-1,-be,-al,pl+1);J(b,x,g,p)
   if v>al:al=v
   if al>=be:return al
  return al
 e=TT.get(h);w=None
 if e and e[0]>=d:
  v=e[1]
  if e[2]==0:return v
  if e[2]==1 and v>=be:return v
  if e[2]==2 and v<=al:return v
  w=e[3]
  if e[2]==1:al=max(al,v)
  elif e[2]==2:be=min(be,v)
  if al>=be:return v
 m=F(b,s)
 if not m:return -100000+pl
 ms=K(b,s,m,w,pl);oa=al;bv=-10**9;bt=ms[0]
 for x in ms:
  g,p,dh=I(b,x);v=-L(b,-s,h^dh,d-1,-be,-al,pl+1);J(b,x,g,p)
  if v>bv:bv=v;bt=x
  if v>al:al=v
  if al>=be:KIL[pl]=(x,KIL.get(pl,(0,))[0]);break
 fl=1 if bv>=be else (2 if bv<=oa else 0)
 if len(TT)>300000:TT.clear()
 TT[h]=(d,bv,fl,bt)
 return bv
def N(p,l,c):
 b=[[0,1,2,-1,-2][".bBwW".index(c)] for c in p.split()[0]];s=1 if c=="black" else -1
 t=[tuple((int(x[i+1])-1)*4+(W.index(x[i])>>1) for i in range(0,len(x),2)) for x in l]
 if len(t)==1:return l[0]
 h=0
 for q in range(32):
  if b[q]:h^=Z[q][b[q]+2]
 h=h^(ZS if s<0 else 0);NOD[0]=0;bt=t[0]
 try:
  for d in range(2,13):
   ms=K(b,s,t,bt,0);bv=-10**9;bm=bt
   for x in ms:
    g,q,dh=I(b,x);v=-L(b,-s,h^dh,d-1,-10**9,10**9,1);J(b,x,g,q)
    if v>bv:bv=v;bm=x
   bt=bm
 except AB:pass
 return "".join(W[(q&3)*2+((q>>2)&1)]+str((q>>2)+1) for q in bt)
def O(p,y):
 try:return json.load(R.urlopen(U+p,json.dumps(y).encode()))
 except Exception:return None
g=O("/game",{})
while g and g.get("status")!="done":
 while g and g.get("status")=="your_move":
  m=N(g["position"],g["legal_moves"],g["colour"]);n=O("/move",{"game":g["game"],"move":m})or O("/move",{"game":g["game"],"move":g["legal_moves"][0]})
  if n is None:sys.exit(1)
  g=n
 if g and g.get("status")=="over":g=O("/game",{})
 else:break
