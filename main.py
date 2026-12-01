import os,json,urllib.request as u
R=[i>>2 for i in range(32)]
F=[(i&3)*2+(R[i]&1)for i in range(32)]
A=[0,0,2,4,7,11,16,0]
P=[0]*32
K=[0]*32
for i in range(32):
 r=R[i];f=F[i];P[i]=A[r]+(3 if 1<r<6 and 1<f<6 else 0)-(f==0 or f==7)+(8 if r==0 and f in(2,6)else 4 if r==0 and f==4 else 0);K[i]=3*(min(f,7-f)+min(r,7-r))-6
def Q(r,f):
 return r*4+((f-(r&1))//2)if 0<=r<8 and 0<=f<8 and r%2==f%2 else -1
ST=[[]for _ in range(32)]
JU=[[]for _ in range(32)]
for i in range(32):
 for dr,df in((-1,-1),(-1,1),(1,-1),(1,1)):
  s=Q(R[i]+dr,F[i]+df);t=Q(R[i]+2*dr,F[i]+2*df)
  if s>=0:ST[i].append((1<<s,s,dr))
  if s>=0 and t>=0:JU[i].append((1<<s,1<<t,dr))
def V(s,k,q):
 return(P[q] if not k else K[q])if s>0 else-(P[31-q] if not k else K[31-q])
TT={}
N=0
BD=9000
class X(Exception):pass
def gn(bm,bk,wm,wk,s):
 om,ok,pm,pk=(bm,bk,wm,wk)if s>0 else(wm,wk,bm,bk)
 oc=bm|bk|wm|wk
 rs=[];st=[]
 def jp(q,k,em,ek,oc,pa,ca):
  f=0
  for mb,lb,dr in JU[q]:
   if(k or dr==s)and(em|ek)&mb and not oc&lb:
    la=lb.bit_length()-1;mi=mb.bit_length()-1
    if not k and((s>0 and R[la]==7)or(s<0 and R[la]==0)):rs.append((pa+(la,),ca+(mi,)));f=1
    elif jp(la,k,em&~mb,ek&~mb,oc&~(1<<q)&~mb|lb,pa+(la,),ca+(mi,)):f=1
    else:rs.append((pa+(la,),ca+(mi,)));f=1
  return f
 b=om|ok
 while b:
  l=b&-b;q=l.bit_length()-1;b^=l;k=1 if ok&l else 0;jp(q,k,pm,pk,oc,(q,),())
  for lb,la,dr in ST[q]:
   if(k or dr==s)and not oc&lb:st.append(((q,la),()))
 return rs if rs else st
def ap(bm,bk,wm,wk,e,m,n,s,mv):
 pa,ca=mv;a=pa[0];z=pa[-1];k=(bk&1<<a)if s>0 else(wk&1<<a)
 pr=not k and((s>0 and R[z]==7)or(s<0 and R[z]==0));nk=k or pr
 e2=e-V(s,k,a)+V(s,nk,z);m2=m+(30*s if pr else 0);n2=n-len(ca)
 if s>0:
  bm2=bm&~(1<<a);bk2=bk&~(1<<a)
  if nk:bk2|=1<<z
  else:bm2|=1<<z
  wm2=wm;wk2=wk
  for c in ca:
   ck=wk&1<<c;e2-=V(-s,ck,c);m2+=s*(130 if ck else 100);wm2&=~(1<<c);wk2&=~(1<<c)
 else:
  wm2=wm&~(1<<a);wk2=wk&~(1<<a)
  if nk:wk2|=1<<z
  else:wm2|=1<<z
  bm2=bm;bk2=bk
  for c in ca:
   ck=bk&1<<c;e2-=V(-s,ck,c);m2+=s*(130 if ck else 100);bm2&=~(1<<c);bk2&=~(1<<c)
 return bm2,bk2,wm2,wk2,e2,m2,n2
def sr(bm,bk,wm,wk,e,m,n,s,d,a,b,q):
 global N
 N+=1
 if N>BD:raise X
 if q>=40:return 0
 ky=(bm,bk,wm,wk,s,q if q>=24 else -1);en=TT.get(ky)
 if en and en[0]>=d:
  v=en[1]
  if en[2]==0:return v
  if en[2]==1:a=max(a,v)
  else:b=min(b,v)
  if a>=b:return v
 mv=gn(bm,bk,wm,wk,s)
 if not mv:return -10000-max(d,0)
 if d<=0:
  cp=[x for x in mv if x[1]]
  if not cp:return s*(e+int(m*(24-n)/96))
  mv=cp
 mv.sort(key=lambda x:(x!=en[3],-len(x[1]))if en else -len(x[1]))
 be=-99999;bv=None;a0=a;b0=b
 for x in mv:
  nb=ap(bm,bk,wm,wk,e,m,n,s,x)
  v=-sr(nb[0],nb[1],nb[2],nb[3],nb[4],nb[5],nb[6],-s,d-1,-b,-a,0 if x[1] else q+1)
  if v>be:be=v;bv=x
  if v>a:a=v
  if a>=b:break
 if len(TT)>300000:TT.clear()
 TT[ky]=(d,be,0 if a0<be<b0 else 1 if be>=b0 else 2,bv)
 return be
def ch(bm,bk,wm,wk,e,m,n,s,q):
 mv=gn(bm,bk,wm,wk,s)
 if len(mv)==1:return mv[0]
 global BD,N
 BD=18000 if len(mv)<=5 else 9000;N=0;be=mv[0];ky=(bm,bk,wm,wk,s,q if q>=24 else -1)
 for d in range(1,17):
  try:sr(bm,bk,wm,wk,e,m,n,s,d,-99999,99999,q)
  except X:break
  be=TT[ky][3]
 return be
U=os.environ['MAKEFUN_ENV_URL']
def po(p,o):
 r=u.Request(U+p,data=json.dumps(o).encode());return json.loads(u.urlopen(r).read())
NM='abcdefgh'
def nm(q):return NM[F[q]]+str(R[q]+1)
while True:
 g=po('/game',{})
 if g.get('status')=='done':break
 if g.get('status')!='your_move':continue
 p=g['position'].split();bd=p[0];s=1 if p[1]=='b' else -1;q=int(p[2])
 bm=bk=wm=wk=e=m=n=0
 for i,c in enumerate(bd):
  if c=='b':bm|=1<<i;e+=P[i];m+=100;n+=1
  elif c=='B':bk|=1<<i;e+=K[i];m+=130;n+=1
  elif c=='w':wm|=1<<i;e-=P[31-i];m-=100;n+=1
  elif c=='W':wk|=1<<i;e-=K[31-i];m-=130;n+=1
 mv=ch(bm,bk,wm,wk,e,m,n,s,q)
 po('/move',{'game':g['game'],'move':''.join(nm(x) for x in mv[0])})
