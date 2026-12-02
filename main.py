import json,os,urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL") or exit("no env")
BUDGET=35000;MATE=100000;INF=10**9
def _sq(r,f):
 return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 else -1
N=[tuple((_sq(r+dr,f+df),_sq(r+2*dr,f+2*df)) for dr,df in ((1,-1),(1,1),(-1,-1),(-1,1))) for r,f in ((i//4,2*(i%4)+(i//4&1)) for i in range(32))]
_D=[(0,1,2,3),(2,3),(),(0,1),(0,1,2,3)]
MT=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
KT=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
def _cap(B,i,p,s,path,caps,out):
 hit=False
 for d in _D[p+2]:
  m,l=N[i][d]
  if m>=0 and l>=0 and B[m]*s<0 and B[l]==0:
   hit=True;q=B[m];B[m]=0;B[i]=0;B[l]=p;r=l//4
   if p*p==1 and r==(7 if p>0 else 0):out.append((path+(l,),caps+(m,)))
   else:_cap(B,l,p,s,path+(l,),caps+(m,),out)
   B[m]=q;B[i]=p;B[l]=0
 if not hit and len(path)>1:out.append((path,caps))
def gen(B,s,co=False):
 caps=[]
 for i,p in enumerate(B):
  if p*s>0:_cap(B,i,p,s,(i,),(),caps)
 if caps or co:return caps
 return [((i,m),()) for i,p in enumerate(B) if p*s>0 for d in _D[p+2] for m,l in [N[i][d]] if m>=0 and B[m]==0]
def apply(B,mv):
 p,c=mv;v=B[p[0]];B[p[0]]=0;cv=[]
 for x in c:cv.append(B[x]);B[x]=0
 l=p[-1];q=2 if v==1 and l//4==7 else (-2 if v==-1 and l//4==0 else v)
 B[l]=q
 return v,tuple(cv)
def undo(B,mv,info):
 path,caps=mv;p,cv=info;B[path[-1]]=0;B[path[0]]=p
 for c,v in zip(caps,cv):B[c]=v
def ev(B,s):
 t=0;u=0;n=0
 for i,p in enumerate(B):
  if p:
   n+=1;g=1 if p>0 else -1;j=i if p>0 else 31-i
   if abs(p)==2:t+=130*g;u+=KT[j]*g
   else:t+=100*g;u+=MT[j]*g
 return (t+u+int(t*(24-n)/96))*s
TT={};KILL={};ND=[0]
class Ab(Exception):pass
def order(B,s,ms,ply,tm):
 def sc(mv):
  p,c=mv
  if p==tm:return -MATE
  if c:return -50000-len(c)*100
  q=B[p[0]]
  return (-6000 if (q==1 and p[-1]>=28) or (q==-1 and p[-1]<4) else 0)+(-5000 if KILL.get(ply)==p else 0)
 return sorted(ms,key=sc)
def qs(B,s,a,b,ply,nc):
 ND[0]+=1
 if ND[0]>BUDGET:raise Ab
 if nc>=40:return 0
 st=ev(B,s)
 if st>=b:return b
 if st>a:a=st
 caps=gen(B,s,True)
 if not caps:return -MATE+ply if not gen(B,s) else a
 for mv in (order(B,s,caps,ply,None) if len(caps)>1 else caps):
  info=apply(B,mv);v=-qs(B,-s,-b,-a,ply+1,0);undo(B,mv,info)
  if v>=b:return b
  if v>a:a=v
 return a
def srch(B,s,d,a,b,ply,nc):
 ND[0]+=1
 if ND[0]>BUDGET:raise Ab
 if nc>=40:return 0
 key=(tuple(B),s,nc);e=TT.get(key);tm=None
 if e and e[0]>=d:
  _,val,fl,tm=e
  if fl==0 or (fl==1 and val>=b) or (fl==2 and val<=a):return val
 ms=gen(B,s)
 if not ms:return -MATE+ply
 if d==0:return qs(B,s,a,b,ply,nc)
 ms=order(B,s,ms,ply,tm) if len(ms)>1 else ms;best=-INF;bm=None;ao=a
 for mv in ms:
  info=apply(B,mv);v=-srch(B,-s,d-1,-b,-a,ply+1,0 if mv[1] else nc+1);undo(B,mv,info)
  if v>best:best=v;bm=mv[0]
  if best>a:a=best
  if a>=b:
   if not mv[1]:KILL[ply]=mv[0]
   break
 if len(TT)>300000:TT.clear()
 TT[key]=(d,best,2 if best<=ao else (1 if best>=b else 0),bm)
 return best
def root(B,s,nc):
 B0=B[:];ms=gen(B,s)
 if len(ms)==1:return ms[0]
 ND[0]=0;TT.clear();KILL.clear();best=ms[0];d=1
 while d<=40:
  try:
   bv=-INF;bm=None
   for mv in order(B,s,ms,0,best[0]):
    info=apply(B,mv);v=-srch(B,-s,d-1,-INF,INF,1,0 if mv[1] else nc+1);undo(B,mv,info)
    if v>bv:bv=v;bm=mv
   best=bm
  except Ab:
   B[:]=B0;break
  d+=1
 return best
def board_of(pos):
 b=[0]*32
 for i,ch in enumerate(pos.split()[0]):
  v="bBwW".find(ch);b[i]=(1,2,-1,-2,0)[v]
 return b
def fmt(path):
 return "".join(chr(97+2*(i%4)+(i//4&1))+str(i//4+1) for i in path)
def post(p,b):
 q=U.Request(E+p,data=json.dumps(b).encode())
 try:
  with U.urlopen(q) as r:return json.load(r)
 except U.error.HTTPError as e:
  return {"status":"err","code":e.code}
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 side=1 if g["colour"]=="black" else -1
 while g["status"]=="your_move":
  B=board_of(g["position"]);nc=int(g["position"].split()[2])
  r=post("/move",{"game":g["game"],"move":fmt(root(B,side,nc)[0])})
  if r.get("status")=="err":r=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
  g=r
