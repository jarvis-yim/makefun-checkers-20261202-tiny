import json as j,os,sys,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
IX={F[i%4*2+i//4%2]+str(i//4+1):i for i in range(32)}
PM=tuple(100+8*(i//4)+3*(i%4 in(1,2))for i in range(32))
PR=PM[::-1]
ST=[[]for _ in range(32)]
JM=[[]for _ in range(32)]
for i in range(32):
 r=i//4;f=i%4*2+r%2
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:
   t=a*4+(b-a%2)//2;ST[i].append((t,dr));a+=dr;b+=df
   if 0<=a<8 and 0<=b<8:JM[i].append((a*4+(b-a%2)//2,t,dr))
MD={(i,l):m for i in range(32)for l,m,d in JM[i]}
def mk(sd,a,b,c,d):return(a,b,c,d)if sd==0 else(c,d,a,b)
def mv(om,ok,sd,p,q):
 if ok>>p&1:return om,ok^1<<p|1<<q
 if sd==0 and q>27 or sd==1 and q<4:return om^1<<p,ok|1<<q
 return om^1<<p|1<<q,ok
def gen(st,sd,co=False):
 bm,bk,wm,wk=st
 om,ok,em,ek=(bm,bk,wm,wk)if sd==0 else(wm,wk,bm,bk)
 oc=bm|bk|wm|wk;caps=[];fw=1-2*sd
 def jc(om,ok,em,ek,pos,path):
  oc=om|ok|em|ek;kg=ok>>pos&1;f=False
  for l,m,dr in JM[pos]:
   if(kg or dr==fw)and(em|ek)>>m&1 and not oc>>l&1:
    f=True
    if em>>m&1:em^=1<<m
    else:ek^=1<<m
    a,b=mv(om,ok,sd,pos,l)
    if not kg and(sd==0 and l>27 or sd==1 and l<4):caps.append((path+(l,),mk(sd,a,b,em,ek)))
    else:jc(a,b,em,ek,l,path+(l,))
  if not f and len(path)>1:caps.append((path,mk(sd,om,ok,em,ek)))
 p=om|ok
 while p:
  l=p&-p;p^=l;i=l.bit_length()-1;jc(om,ok,em,ek,i,(i,))
 if caps or co:return caps,[]
 qui=[]
 p=om|ok
 while p:
  l=p&-p;p^=l;i=l.bit_length()-1;kg=ok>>i&1
  for j,dr in ST[i]:
   if(kg or dr==fw)and not oc>>j&1:
    a,b=mv(om,ok,sd,i,j);qui.append(((i,j),mk(sd,a,b,em,ek)))
 return caps,qui
def S(b,t):
 v=0
 while b:
  l=b&-b;b^=l;v+=t[l.bit_length()-1]
 return v
def ev(a,b,c,d):return S(a,PM)+260*b.bit_count()-S(c,PR)-260*d.bit_count()
def apply(st,sd,path):
 bm,bk,wm,wk=st
 om,ok,em,ek=(bm,bk,wm,wk)if sd==0 else(wm,wk,bm,bk)
 a,b=mv(om,ok,sd,path[0],path[-1])
 for x,y in zip(path,path[1:]):
  if abs(x//4-y//4)==2:
   m=MD[(x,y)]
   if em>>m&1:em^=1<<m
   else:ek^=1<<m
 return mk(sd,a,b,em,ek)
T={}
N=[0]
BUD=24000
Cut=Exception
def qs(st,sd,al,be,nc):
 N[0]+=1
 if N[0]>BUD:raise Cut
 v=ev(*st)
 if sd:v=-v
 v+=4
 if v>=be:return v
 if v>al:al=v
 for p,s2 in gen(st,sd,True)[0]:
  v=-qs(s2,1-sd,-be,-al,0)
  if v>=be:return v
  if v>al:al=v
 return al
def neg(st,sd,d,al,be,pl,nc):
 N[0]+=1
 if N[0]>BUD:raise Cut
 if nc>=40:return 0
 e=k=0
 if d>0:
  k=st+(sd,nc);e=T.get(k)
  if e and e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]>0:al=max(al,e[1])
   else:be=min(be,e[1])
   if al>=be:return e[1]
 caps,qui=gen(st,sd)
 if not(caps or qui):return-100000+pl
 if d<=0:return qs(st,sd,al,be,nc)
 ao=al;bv=-10**9
 qui.sort(key=lambda x:-((PM if sd==0 else PR)[x[0][-1]]))
 for p,s2 in sorted(caps,key=lambda x:-len(x[0]))+qui:
  c=0 if abs(p[0]//4-p[-1]//4)!=1 else nc+1
  v=-neg(s2,1-sd,d-1,-be,-al,pl+1,c)
  if v>bv:bv=v
  if v>al:al=v
  if al>=be:break
 if abs(bv)<90000:T[k]=(d,bv,(bv>=be)-(bv<=ao))
 return bv
def best(st,sd,legal,nc):
 ps=[(m,[IX[m[i:i+2]]for i in range(0,len(m),2)])for m in legal]
 if len(ps)==1:return ps[0][0]
 N[0]=0;bm=ps[0][0]
 for d in range(2,13):
  try:
   al=-10**9;cur=None;cv=-10**9
   for m,p in ps:
    c=0 if abs(p[0]//4-p[-1]//4)!=1 else nc+1
    v=-neg(apply(st,sd,p),1-sd,d-1,-10**9,-al,1,c)
    if v>cv:cv=v;cur=m
    if v>al:al=v
   bm=cur
  except Cut:break
 return bm
def post(p,b):
 q=u.Request(U+p,data=j.dumps(b).encode())
 try:
  with u.urlopen(q) as r:return j.load(r)
 except Exception:return{"error":1}
def parse(s):
 b=[0,0,0,0]
 for i,ch in enumerate(s.split()[0]):
  if ch!='.':b['bBwW'.index(ch)]|=1<<i
 return tuple(b)
while 1:
 g=post("/game",{})
 if g.get("status")=="done":break
 if"error"in g:sys.exit(1)
 while g.get("status")=="your_move":
  sd=g["colour"]!="black"
  m=best(parse(g["position"]),sd,g["legal_moves"],int(g["position"].split()[2]))
  h=post("/move",{"game":g["game"],"move":m})
  if"error"in h:
   h=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   if"error"in h:sys.exit(1)
  g=h
