import json,os,urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL","http://env:8080")
DR=(1,1,-1,-1);DF=(-1,1,-1,1)
S=[-1]*128;J=[-1]*128
for s in range(32):
 for d in range(4):
  r=s>>2;f=(s&3)*2+((s>>2)&1)
  a=r+DR[d];b=f+DF[d]
  if 0<=a<8 and 0<=b<8:S[s*4+d]=a*4+(b>>1)
  a+=DR[d];b+=DF[d]
  if 0<=a<8 and 0<=b<8:J[s*4+d]=a*4+(b>>1)
S+=S[:32];J+=J[:32]
def dd(p,us):return(0,1,2,3)if p%2<1 else(2*us,2*us+1)
def g(bd,us):
 o=[]
 for s in range(32):
  p=bd[s]
  if p and(p>2)==us:
   bd[s]=0
   for d in dd(p,us):
    l=J[s*4+d];m=S[s*4+d]
    if l>=0 and not bd[l]:
     q=bd[m]
     if q and(q>2)!=us:bd[m]=0;jp(bd,l,p,us,[s,l],[m],o);bd[m]=q
   bd[s]=p
 if o:return o,1
 for s in range(32):
  p=bd[s]
  if p and(p>2)==us:
   for d in dd(p,us):
    t=S[s*4+d]
    if t>=0 and not bd[t]:o.append(([s,t],[],p%2>0 and(t>27 if us==0 else t<4)))
 return o,0
def jp(bd,s,p,us,pa,ta,o):
 a=0
 for d in dd(p,us):
  l=J[s*4+d];m=S[s*4+d]
  if l>=0 and not bd[l] and bd[m] and(bd[m]>2)!=us:
   a=1;q=bd[m];bd[m]=0;pa.append(l);ta.append(m)
   if p%2<1 or not(l>27 if us==0 else l<4):jp(bd,l,p,us,pa,ta,o)
   else:o.append((pa[:],ta[:],1))
   ta.pop();pa.pop();bd[m]=q
 if not a and ta:o.append((pa[:],ta[:],0))
P=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
K=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
Z=[]
x=123456789
for i in range(160):
 x=(x*1103515245+12345)&0x7FFFFFFF;Z.append(x)
M=10**6;I=10**9;A=100;KV=130
def ev(bd,us,y=0):
 m=q=n=0
 for s in range(32):
  p=bd[s]
  if p:
   n+=1;w=1 if p<3 else -1
   m+=w*(A if p%2 else KV);q+=w*((P if p%2 else K)[s if p<3 else 31-s])
 v=m+q+int(m*(24-n)/96)
 return v+3*y if not us else 3*y-v
class Sr:
 def __init__(s,d):s.d=d;s.n=0;s.l=0;s.a=0;s.t={};s.u=[]
 def go(s,bd,us,Q,pl):
  b=None
  for d in range(1,s.d+1):
   s.a=0
   c,m=s.rt(bd,us,Q,d,pl)
   if s.a and b:break
   b=(c,m)
   if abs(c)>M-200:break
  return b
 def rt(s,bd,us,Q,d,pl):
  ms,_=g(bd,us)
  if not ms[0]:return(-M+pl,None)
  ms=s.od(bd,ms)
  al=-I;bm=ms[0]
  for m in ms:
   mk(bd,m,s.u)
   c=-s.pv(bd,us^1,0 if m[1]else Q+1,d-1,-I,-al,pl+1)
   um(bd,m,s.u)
   if s.a:break
   if c>al:al=c;bm=m
  return al,bm
 def pv(s,bd,us,Q,d,al,be,pl):
  if s.l and s.n>=s.l:s.a=1;return -I
  s.n+=1
  if Q>39 or pl>399:return 0
  ms,cp=g(bd,us)
  if not ms:return -M+pl
  z=0
  for i in range(32):
   if bd[i]:z^=Z[bd[i]*32+i]
  z=(z,us,Q)
  e=s.t.get(z);tm=None
  if e:
   if e[1]>=d:
    f=e[2]
    if f==0:return e[0]
    if f==1 and e[0]>=be:return e[0]
    if f==2 and e[0]<=al:return e[0]
   tm=e[3]
  if d<1 and not cp:return ev(bd,us,len(ms))
  ms=s.od(bd,ms,tm)
  b=-I;f=2
  for m in ms:
   mk(bd,m,s.u)
   c=-s.pv(bd,us^1,0 if m[1]else Q+1,d-1,-be,-al,pl+1)
   um(bd,m,s.u)
   if s.a:return -I
   if c>b:b=c;tm=m
   if c>al:
    al=c;f=0
    if al>=be:
     f=1;break
  if len(s.t)<3e5:s.t[z]=(b,d,f,tm)
  return b
 def od(s,bd,ms,tm=None):
  def k(m):
   if m is tm:return -3
   if not m[1]:return 5
   v=m[2]*(KV-A)
   for t in m[1]:v+=KV if bd[t]%2<1 else A
   return -v
  return sorted(ms,key=k)
def mk(bd,m,u):
 p=m[0];q=bd[p[0]]
 u.append([(t,bd[t])for t in m[1]])
 bd[p[0]]=0
 for t in m[1]:bd[t]=0
 bd[p[-1]]=2+(q>2)*2 if m[2]else q
def um(bd,m,u):
 p=m[0];q=bd[p[-1]]
 bd[p[-1]]=0
 bd[p[0]]=q-(q%2<1)if m[2]else q
 for s,p in u.pop():bd[s]=p
def nm(s):return"abcdefgh"[(s&3)*2+((s>>2)&1)]+str(1+(s>>2))
def ps(t):
 a=t.split()
 return[".bBwW".index(c)for c in a[0]],a[1]=="w",int(a[2])
def po(u,b):
 return json.load(U.urlopen(U.Request(E+u,data=json.dumps(b).encode(),headers={"content-type":"application/json"})))
def N(m):return"".join(nm(s)for s in m[0])
def mv(G):
 L=G["legal_moves"]
 if len(L)<2:return L[0]
 bd,us,Q=ps(G["position"])
 ms,cp=g(bd,us)
 if cp:return N(max(ms,key=lambda m:(len(m[1]),m[2])))
 s=Sr(64)
 s.l=max(600,40000*90//(90+G["plies"]*3))
 return N(s.go(bd,us,Q,G["plies"])[1])
def main():
 while 1:
  G=po("/game",{})
  if G["status"]=="done":break
  while G["status"]=="your_move":
   G=po("/move",{"game":G["game"],"move":mv(G)})
if __name__=="__main__":main()
