import json,os,sys,urllib.request as q
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
F="abcdefgh"
NM=[""]*32
NB=[[]for _ in range(32)]
ST=[[]for _ in range(32)]
PM=[0]*32
PK=[0]*32
MR=[0]*32
for s in range(32):
 r=s//4;f=(s%4)*2+(r&1);NM[s]=F[f]+str(r+1);MR[s]=(7-r)*4+(7-f)//2
 c=3-abs(f-3.5);PM[s]=int(6*r+c);PK[s]=int(2*c+2*(3-abs(r-3.5)))
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:
   ST[s].append(a*4+b//2);d,e=r+2*dr,f+2*df
   if 0<=d<8 and 0<=e<8:NB[s].append((d*4+e//2,a*4+b//2))
def jp(b,sd,s,p,ph,vl):
 o=[]
 for l,v in NB[s]:
  w=b[v]
  if w and(w<3)!=(sd>0) and not b[l] and(p&1==0 or(l//4-s//4)*sd>0):
   n=bytearray(b);n[s]=0;n[v]=0;n[l]=p;u=vl+(300 if w&1==0 else 100)
   if p&1 and l//4==(7 if sd>0 else 0):o.append((ph+(l,),u+30))
   else:
    z=jp(bytes(n),sd,l,p,ph+(l,),u);o+=z if z else[(ph+(l,),u)]
 return o
def gn(b,sd):
 c=[]
 for s,p in enumerate(b):
  if p and(p<3)==(sd>0):c+=jp(b,sd,s,p,(s,),0)
 if c:return c,1
 m=[]
 for s,p in enumerate(b):
  if p and(p<3)==(sd>0):
   for t in ST[s]:
    if not b[t] and(p&1==0 or(t//4-s//4)*sd>0):m.append(((s,t),30 if p&1 and t//4==(7 if sd>0 else 0) else 0))
 return m,0
def md(a,z):
 r=a//4;f=(a%4)*2+(r&1);s=z//4;g=(z%4)*2+(s&1);return(r+s)//2*4+(f+g)//2//2
def ap(b,mv):
 n=bytearray(b);p=n[mv[0]];n[mv[0]]=0;c=0
 for a,z in zip(mv,mv[1:]):
  if abs(z//4-a//4)==2:n[md(a,z)]=0;c=1
 n[mv[-1]]=2 if p==1 and mv[-1]//4==7 else 4 if p==3 and mv[-1]//4==0 else p
 return bytes(n),c
def ev(b,sd,nc):
 t=0;n=0
 for s,p in enumerate(b):
  if p==1:t+=100+PM[s];n+=1
  elif p==2:t+=300+PK[s];n+=1
  elif p==3:t-=100+PM[MR[s]];n+=1
  elif p==4:t-=300+PK[s];n+=1
 if n<12:t+=t*(12-n)//16
 return t*sd*(40-nc)//40
TT={}
ND=[0]
LM=8000
KI=[[0,0]for _ in range(64)]
HI=[0]*1024
class X(Exception):pass
def sr(b,sd,d,a,be,pl,nc):
 if nc>=40:return 0
 ND[0]+=1
 if ND[0]>LM:raise X
 k=(b,sd,nc);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 mv,cp=gn(b,sd)
 if not mv:return-9999+pl
 if d<=0 and not cp:return ev(b,sd,nc)
 if d<=0:
  v=ev(b,sd,nc)
  if v>=be:return v
  a=max(a,v)
 mv.sort(key=lambda x:-(x[1]+2000*(x[0] in KI[pl])+HI[x[0][0]*32+x[0][1]]))
 if e:
  for i,(m,v) in enumerate(mv):
   if m==e[3]:mv.insert(0,mv.pop(i));break
 bs=None;bv=-99999;fl=2
 for m,v in mv:
  nb,c2=ap(b,m)
  s=-sr(nb,-sd,d-1,-be,-a,pl+1,0 if c2 else nc+1)
  if s>bv:bv=s;bs=m
  if s>a:a=s
  if a>=be:
   fl=1
   if v<100:KI[pl][1]=KI[pl][0];KI[pl][0]=m;HI[m[0]*32+m[1]]+=d*d
   break
 if d>=1 and abs(bv)<9000:TT[k]=(d,bv,fl,bs)
 return bv
def bt(b,sd,nc):
 mv,cp=gn(b,sd)
 if len(mv)==1:return mv[0][0]
 mv.sort(key=lambda m:-m[1]);bm=mv[0][0]
 for d in range(1,13):
  ND[0]=0
  try:
   sc=[];a=-99999
   for m,v in mv:
    nb,c2=ap(b,m)
    s=-sr(nb,-sd,d-1,-99999,-a,1,0 if c2 else nc+1)
    sc.append((s,m,v))
    if s>a:a=s
   sc.sort(key=lambda x:-x[0]);bm=sc[0][1];mv=[(m,v)for s,m,v in sc]
  except X:break
 if len(TT)>200000:TT.clear()
 return bm
V={'.':0,'b':1,'B':2,'w':3,'W':4}
def post(p,y):
 r=q.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with q.urlopen(r,timeout=8)as z:return json.load(z)
 except Exception as e:return{"error":str(e)}
while 1:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  ps=g["position"].split();b=bytes(V[c]for c in ps[0]);sd=1 if g["colour"]=="black" else-1
  m=bt(b,sd,int(ps[2]));mv="".join(NM[s]for s in m)
  h=post("/move",{"game":g["game"],"move":mv})
  if h.get("error")or h.get("status")not in("your_move","over"):
   h=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   if h.get("error"):sys.exit("move failed")
  g=h
 print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)
