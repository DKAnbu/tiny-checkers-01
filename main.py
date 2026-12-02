import json,os,sys,urllib.request as u
E=os.getenv("MAKEFUN_ENV_URL")
if not E:sys.exit()
def post(p,b):
 try:
  q=u.Request(E+p,data=json.dumps(b).encode())
  with u.urlopen(q,timeout=9) as r:return json.load(r)
 except Exception:return{"status":"err"}
RF=[(i//4,(i%4)*2+(i//4&1))for i in range(32)]
def sq(f,r):return r*4+(f-(r&1))//2
N=[[(sq(f+df,r+dr)if 0<=r+dr<8 and 0<=f+df<8 else-1,df,sq(f+2*df,r+2*dr)if 0<=r+2*dr<8 and 0<=f+2*df<8 else-1)for dr,df in((1,-1),(1,1),(-1,-1),(-1,1))]for r,f in RF]
M=[sq(f,7-r)for r,f in RF]
PM,PK=zip(*[(r*7+(2<=f<=5)*4+(r==0)*5,(5-abs(f-3)-abs(r-3))*3)for r,f in RF])
def val(p,i):return(0,100+PM[i],300+PK[i],-100-PM[M[i]],-300-PK[M[i]])[p]
S=[0];T={};ND=[0];LIM=18000;K=[[0,0]for _ in range(32)]
class A(Exception):pass
def dirs(p,t,i):return N[i]if p%2==0 else N[i][:2]if t==0 else N[i][2:]
def jumps(B,i,p,t,path,out):
 f=False
 for j,df,k in dirs(p,t,i):
  if k<0:continue
  q=B[j]
  if q and not B[k]and(q>2)==(t==0):
   f=True;c=B[j];B[j]=0;B[i]=0;B[k]=p;r=k//4
   if p==1 and r==7 or p==3 and r==0:out.append(path+[k])
   else:jumps(B,k,p,t,path+[k],out)
   B[k]=0;B[j]=c;B[i]=p
 if not f and len(path)>1:out.append(path)
def gen(B,t):
 m=[];s=[]
 for i,p in enumerate(B):
  if p and(p<3)==(t==0):
   jumps(B,i,p,t,[i],m)
   if not m:
    for j,df,k in dirs(p,t,i):
     if j>=0 and B[j]==0:s.append([i,j])
 return m or s
def cval(B,m):
 v=0
 for a,b in zip(m,m[1:]):
  ra,fa=RF[a];rb,fb=RF[b]
  if abs(rb-ra)!=2:continue
  v+=(0,100,300,100,300)[B[sq((fa+fb)//2,(ra+rb)//2)]]
 return v
def apply(B,m):
 p=B[m[0]];c=[];r=m[-1]//4;w=p+1 if p==1 and r==7 or p==3 and r==0 else p;d=val(w,m[-1])-val(p,m[0]);B[m[0]]=0
 for a,b in zip(m,m[1:]):
  ra,fa=RF[a];rb,fb=RF[b]
  if abs(rb-ra)!=2:continue
  x=sq((fa+fb)//2,(ra+rb)//2);c.append((x,B[x]));d-=val(B[x],x);B[x]=0
 B[m[-1]]=w;S[0]+=d
 return p,c,d
def undo(B,m,p,c,d):
 B[m[-1]]=0;B[m[0]]=p;S[0]-=d
 for x,q in c:B[x]=q
def qs(B,t,a,be,pl):
 ND[0]+=1
 if ND[0]>LIM:raise A
 s=S[0]+8 if t==0 else-S[0]+8
 if s>=be:return be
 if s>a:a=s
 ms=gen(B,t)
 if not ms:return-99999+pl
 if abs(ms[0][1]//4-ms[0][0]//4)<2:return a
 for m in ms:
  p,c,d=apply(B,m);v=-qs(B,1-t,-be,-a,pl+1);undo(B,m,p,c,d)
  if v>a:a=v
  if a>=be:return be
 return a
def sr(B,t,d,a,be,pl):
 ND[0]+=1
 if ND[0]>LIM:raise A
 if d<=0:return qs(B,t,a,be,pl)
 k=(bytes(B),t,d);z=T.get(k);a0=a
 if z:
  s,fl,mv=z
  if fl==0:return s
  if fl==1 and s>a:a=s
  elif fl==-1 and s<be:be=s
  if a>=be:return s
 ms=gen(B,t)
 if not ms:return-99999+pl
 ms.sort(key=lambda m:-cval(B,m))
 for km in K[pl]+([z[2]]if z else[]):
  if km and km in ms:ms.remove(km);ms.insert(0,km)
 best=-1e9;bm=None
 for m in ms:
  p,c,dl=apply(B,m);v=-sr(B,1-t,d-1,-be,-a,pl+1);undo(B,m,p,c,dl)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:
   if not cval(B,m):K[pl][1]=K[pl][0];K[pl][0]=m
   break
 T[k]=(best,0 if a0<best<be else(1 if best>=be else-1),bm)
 if len(T)>99999:T.clear()
 return best
def ps(s):return[sq(ord(s[i])-97,int(s[i+1])-1)for i in range(0,len(s),2)]
def choose(B,t,legal):
 S[0]=sum(val(p,i)for i,p in enumerate(B)if p)
 for k in K:k[0]=k[1]=0
 legal=[ps(s)for s in legal]
 if len(legal)==1:return legal[0]
 best=legal[0];bl=None
 for d in range(1,13):
  try:
   ND[0]=0;a=-1e9;cb=None
   ms=gen(B,t)
   ms.sort(key=lambda m:-cval(B,m))
   if bl in ms:ms.remove(bl);ms.insert(0,bl)
   for m in ms:
    p,c,dl=apply(B,m);v=-sr(B,1-t,d-1,-1e9,-a,1);undo(B,m,p,c,dl)
    if v>a:a=v;cb=m
   best=cb;bl=cb
  except A:break
 return best
def parse(pos):
 f=pos.split();B=[0]*32
 for i,ch in enumerate(f[0]):B[i]=".bBwW".index(ch)
 return B,0 if f[1]=="b"else 1
while True:
 g=post("/game",{})
 if g.get("status")in("done","err"):break
 while g.get("status")=="your_move":
  B,t=parse(g["position"]);legal=g["legal_moves"]
  mv=choose(B,t,legal);s="".join("abcdefgh"[RF[j][1]]+str(RF[j][0]+1)for j in mv)
  g2=post("/move",{"game":g["game"],"move":s})
  if g2.get("status")=="err":
   g2=post("/move",{"game":g["game"],"move":legal[0]})
   if g2.get("status")=="err":
    post("/resign",{"game":g["game"]});g=post("/game",{});break
  g=g2
