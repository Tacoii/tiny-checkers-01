import json,os,sys
import urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit()
ST=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=r+(1 if d<2 else -1);b=f+(-1 if d%2 else 1)
  if 0<=a<8 and 0<=b<8:ST[q*4+d]=a*4+(b>>1)
JU=[ST[ST[q*4+d]*4+d] if ST[q*4+d]>=0 else -1 for q in range(32) for d in range(4)]
DR=(range(2),range(2,4),range(4))
ND=0;BD=0;TT={}
class AB(Exception):pass
def nm(q):
 r=q>>2;return "abcdefgh"[(q&3)*2+(r&1)]+str(r+1)
def post(p,b):
 with R.urlopen(R.Request(U+p,data=json.dumps(b).encode())) as r:return json.load(r)
def jp(m0,m1,e0,e1,i,k,s,dr,pa,cc,out,st=ST,ju=JU):
 occ=m0|m1|e0|e1;g=0
 for d in dr:
  md=st[i*4+d];l=ju[i*4+d]
  if l>=0 and not (occ>>l)&1:
   bit=1<<md
   if (e0|e1)&bit:
    g=1
    if e0&bit:n0,n1=e0^bit,e1
    else:n0,n1=e0,e1^bit
    pa.append(l);cc.append(md)
    if not k and ((s>0 and l>27) or (s<0 and l<4)):out.append((tuple(pa),tuple(cc)))
    else:jp(m0,m1,n0,n1,l,k,s,dr,pa,cc,out)
    pa.pop();cc.pop()
 if not g and len(pa)>1:out.append((tuple(pa),tuple(cc)))
def gen(M,s,st=ST):
 bm,bk,wm,wk=M
 if s>0:m0,m1,e0,e1=bm,bk,wm,wk
 else:m0,m1,e0,e1=wm,wk,bm,bk
 out=[];mm=m0|m1;occ=m0|m1|e0|e1
 while mm:
  lb=mm&-mm;i=lb.bit_length()-1;mm^=lb
  k=1 if (m1>>i)&1 else 0
  jp(m0 if k else m0^lb,m1^lb if k else m1,e0,e1,i,k,s,DR[2] if k else DR[s<0],[i],[],out)
 if out:return out
 mm=m0|m1
 while mm:
  lb=mm&-mm;i=lb.bit_length()-1;mm^=lb
  k=1 if (m1>>i)&1 else 0
  for d in (DR[2] if k else DR[s<0]):
   j=st[i*4+d]
   if j>=0 and not (occ>>j)&1:out.append(((i,j),()))
 return out
def ap(M,s,mv,S):
 bm,bk,wm,wk=M;pa,cc=mv;i=pa[0];l=pa[-1];e,m,n=S;bit=1<<i;lb=1<<l
 if s>0:mo,ko,eo,ek,Tm,Tk,Te,Tek,pr,sg=bm,bk,wm,wk,EB,EK,EW,EWK,l>27,1
 else:mo,ko,eo,ek,Tm,Tk,Te,Tek,pr,sg=wm,wk,bm,bk,EW,EWK,EB,EK,l<4,-1
 for c in cc:
  if (eo>>c)&1:e-=Te[c];eo&=~(1<<c);m+=100*sg
  else:e-=Tek[c];ek&=~(1<<c);m+=130*sg
  n-=1
 if mo&bit:
  e+=Tm[l]-Tm[i];mo=(mo^bit)|lb
  if pr:mo^=lb;ko|=lb;e+=Tk[l]-Tm[l];m+=30*sg
 else:e+=Tk[l]-Tk[i];ko=(ko^bit)|lb
 return ((mo,ko,eo,ek) if s>0 else (eo,ek,mo,ko)),(e,m,n)
AD=(0,0,2,4,7,11,16,0);EB=[0]*32;EK=[0]*32
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);c=3 if 1<r<6 and 1<f<6 else 0;g=-(f in(0,7))
 EB[i]=100+AD[r]+c+g+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)
 EK[i]=130+3*(min(f,7-f)+min(r,7-r))-6
EW=[-EB[31-i] for i in range(32)];EWK=[-EK[31-i] for i in range(32)]
def evp(M):
 e=m=n=0
 for x,T,v in((M[0],EB,100),(M[1],EK,130),(M[2],EW,-100),(M[3],EWK,-130)):
  while x:
   lb=x&-x;e+=T[lb.bit_length()-1];m+=v;n+=1;x^=lb
 return e,m,n
def sr(M,s,d,a,be,pl,q,S):
 global ND;ND+=1
 if ND>BD:raise AB
 if q>=40:return 0
 tm=None
 if d>0:
  k=(M,s,q if q>=24 else -1)
  if k in TT:
   dd,v,fl,tm=TT[k]
   if dd>=d:
    if fl==0 or(fl==1 and v<=a)or(fl==2 and v>=be):return v
 ms=gen(M,s)
 if not ms:return -100000+pl
 if d<=0 and not ms[0][1]:return s*(S[0]+int(S[1]*(24-S[2])/96))
 if d>0:
  ms.sort(key=lambda m:(0 if m==tm else 1,-len(m[1])))
 else:ms.sort(key=lambda m:-len(m[1]))
 best=-1000000;bmv=ms[0];fa=a
 for m in ms:
  nM,nS=ap(M,s,m,S);nq=0 if m[1] else q+1
  v=-sr(nM,-s,d-1,-be,-a,pl+1,nq,nS)
  if v>best:best=v;bmv=m
  if best>a:a=best
  if a>=be:break
 if d>0:TT[k]=(d,best,1 if best<=fa else 2 if best>=be else 0,bmv)
 return best
def choose(M,s,q0):
 global ND,BD
 ms=gen(M,s)
 if len(ms)==1:return ms[0]
 BD=18000 if len(ms)<=5 else 9000
 if len(TT)>3e5:TT.clear()
 S0=evp(M);best=ms[0];d=1
 while d<=16:
  ND=0
  try:
   a=-1000000
   ms.sort(key=lambda m:(0 if m is best else 1,-len(m[1])))
   for m in ms:
    nM,nS=ap(M,s,m,S0)
    v=-sr(nM,-s,d-1,-1000000,-a,1,0 if m[1] else q0+1,nS)
    if v>a:a=v;best=m
  except AB:break
  d+=1
 return best
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  t=g["position"].split()
  mm=[0,0,0,0];D={"b":0,"B":1,"w":2,"W":3}
  for i,c in enumerate(t[0]):
   if c in D:mm[D[c]]|=1<<i
  mv=choose(tuple(mm),1 if t[1]=="b" else -1,int(t[2]) if len(t)>2 else 0)
  g=post("/move",{"game":g["game"],"move":"".join(nm(q) for q in mv[0])})
