import json,os,random,urllib.request as U
R=random.Random(7);H=N=BG=0;T=[];ST=[]
Z=[R.getrandbits(64) for _ in range(161)]
DR=1,1,-1,-1;DF=-1,1,-1,1;S=[-1]*128;J=[-1]*128
D=[0]*5;D[1]=(0,1);D[3]=(2,3);D[2]=D[4]=(0,1,2,3)
P=[0,3,7,11,16,22,30,36];C=[0,1,3,5,5,3,1,0]
A=[[0]*32 for _ in range(3)]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 A[1][s]=100+P[r]+C[f];A[2][s]=130-2*(abs(2*r-7)+abs(2*f-7))
 for d in 0,1,2,3:
  a=r+DR[d];c=f+DF[d]
  if 0<=a<8 and 0<=c<8:S[s*4+d]=a*4+(c>>1)
  a+=DR[d];c+=DF[d]
  if 0<=a<8 and 0<=c<8:J[s*4+d]=a*4+(c>>1)

def cr(b,s,p,us,pa,ca,o):
 n=0
 for d in D[p]:
  l=J[s*4+d];m=S[s*4+d]
  if l>=0 and not b[l] and b[m] and b[m]//3!=p//3:
   n=1;q=b[m];b[m]=0;pa.append(l);ca.append(m)
   if not p%2 or not(l>27 if us==0 else l<4):cr(b,l,p,us,pa,ca,o)
   else:o.append((pa[:],ca[:],1))
   ca.pop();pa.pop();b[m]=q
 if not n and ca:o.append((pa[:],ca[:],0))

def g(b,us):
 o=[]
 for s,p in enumerate(b):
  if p and p//3==us:
   b[s]=0
   for d in D[p]:
    l=J[s*4+d];m=S[s*4+d]
    if l>=0 and not b[l] and b[m] and b[m]//3!=us:
     q=b[m];b[m]=0;cr(b,l,p,us,[s,l],[m],o);b[m]=q
   b[s]=p
 if o:return o
 for s,p in enumerate(b):
  if p and p//3==us:
   for d in D[p]:
    t=S[s*4+d]
    if t>=0 and not b[t]:o.append(([s,t],[],p%2 and(t>27 if us==0 else t<4)))
 return o

def mk(b,m):
 global H
 s=m[0][0];e=m[0][-1];p=b[s];b[s]=0;H^=Z[s*5+p]^Z[s*5]
 ST.append((s,p,[(t,b[t]) for t in m[1]],e))
 for t in m[1]:q=b[t];b[t]=0;H^=Z[t*5+q]^Z[t*5]
 b[e]=p+m[2];H^=Z[e*5]^Z[e*5+b[e]]^Z[160]

def um(b):
 global H
 s,p,c,e=ST.pop();H^=Z[s*5+p]^Z[s*5]^Z[e*5]^Z[e*5+b[e]]^Z[160]
 b[e]=0;b[s]=p
 for t,q in c:b[t]=q;H^=Z[t*5+q]^Z[t*5]

def ev(b,us,nmv):
 o=q=n=0
 for s,p in enumerate(b):
  if p:
   n+=1;a=A[1+(p-1&1)][s if p<3 else 31-s]
   if p//3==us:o+=a
   else:q+=a
 z=o-q
 return z+z*(32-n)//12+3*nmv

def ab(b,us,d,al,be,ply,tm=None):
 global N
 N+=1
 if N>BG:return ev(b,us,0)
 h=H;e=T[h&262143]
 if e and e[0]==h and e[1]>=d:
  v=e[2];f=e[3]
  if not f:return v
  if f==1:al=max(al,v)
  else:be=min(be,v)
  if al>=be:return v
  tm=e[4]
 ms=g(b,us)
 if not ms:return -32768+ply
 if d<1 and not ms[0][1]:return ev(b,us,len(ms))
 ms.sort(key=lambda m:(m!=tm,-len(m[1])))
 bs=-32768;fl=2;bm=None
 for m in ms:
  mk(b,m);v=-ab(b,us^1,d-1,-be,-al,ply+1);um(b)
  if v>bs:bs=v;bm=m
  if v>al:
   al=v;fl=0
   if al>=be:fl=1;break
 T[h&262143]=(h,d,bs,fl,bm)
 return bs

def pick(b,us,lm,bg):
 global N,BG,H
 o=g(b,us)
 if len(o)<2:return lm[0]
 H=N=0;BG=bg;T[:]=[None]*262144
 for s,p in enumerate(b):H^=Z[s*5+p]
 best=o[0]
 for d in range(1,99):
  al=-32768;cur=None
  for m in o:
   mk(b,m);v=-ab(b,us^1,d-1,-32768,-al,1);um(b)
   if v>al:al=v;cur=m
  if N>BG:break
  best=cur;o.sort(key=lambda m:m!=best)
 return "".join("abcdefgh"[(s&3)*2+(s>>2&1)]+str(1+(s>>2)) for s in best[0])

def o(u,x):return json.load(U.urlopen(U.Request(u,json.dumps(x).encode(),{"content-type":"application/json"})))
def main():
 u=os.environ["MAKEFUN_ENV_URL"].rstrip("/")
 while 1:
  r=o(u+"/game",{})
  while r["status"]=="busy":r=o(u+"/game",{})
  if r["status"]!="your_move":break
  p=r["position"].split();b=[".bBwW".index(c) for c in p[0]]
  o(u+"/move",{"game":r["game"],"move":pick(b,p[1]>"b",r["legal_moves"],max(9000,110000//(1+r["plies"]//8)))})
if __name__=="__main__":main()
