import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
F="abcdefgh"
N=[]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);t=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   p,q=r+2*a,f+2*b;t.append((x*4+(y>>1),p*4+(q>>1)if 0<=p<8 and 0<=q<8 else-1,a))
 N.append(t)
A=[0]*32;B=[0]*32;C=[0]*32;D=[0]*32
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 A[s]=100+7*r+(3 if 2<=f<=5 else 0);B[s]=300+4*(3-int(abs(f-3.5)))
for s in range(32):
 m=(7-(s>>2))*4+(s&3);C[s]=A[m];D[s]=B[m]
T={};O=[0];L=[100000]
def V(b):
 t=0
 for s,p in enumerate(b):
  if p==1:t+=A[s]
  elif p==2:t+=B[s]
  elif p==3:t-=C[s]
  elif p==4:t-=D[s]
 return t
def J(b,s,p,h,k,o):
 d=1 if p==1 else-1 if p==3 else 0;f=0
 for a,q,r in N[s]:
  if q<0 or(d and r!=d):continue
  m=b[a]
  if m and(m>2)!=(p>2)and not b[q]:
   f=1;b[s]=0;b[a]=0;b[q]=p
   if(p&1)and((p==1 and q>>2==7)or(p==3 and q>>2==0)):o.append((h+(q,),k+(a,)))
   elif J(b,q,p,h+(q,),k+(a,),o):pass
   else:o.append((h+(q,),k+(a,)))
   b[q]=0;b[a]=m;b[s]=p
 return f
def G(b,w):
 c=[]
 for s in range(32):
  p=b[s]
  if p and(p>2)==bool(w):J(b,s,p,(s,),(),c)
 if c:return c
 o=[];d=1 if w==0 else-1
 for s in range(32):
  p=b[s]
  if p and(p>2)==bool(w):
   for a,q,r in N[s]:
    if p&1 and r!=d:continue
    if not b[a]:o.append(((s,a),()))
 return o
def P(b,m):
 h,k=m;p=b[h[0]];b[h[0]]=0
 for t in k:b[t]=0
 l=h[-1]
 if(p&1)and((p==1 and l>>2==7)or(p==3 and l>>2==0)):p+=1
 b[l]=p;return p
def U(b,m,p,t):
 h,k=m;b[h[-1]]=0
 for a,q in zip(k,t):b[a]=q
 b[h[0]]=p
class X(Exception):pass
def Q(b,w,a,c):
 O[0]+=1
 if O[0]>L[0]:raise X
 s=V(b)if w==0 else-V(b)
 if s>=c:return c
 if s>a:a=s
 m=G(b,w)
 if not m or m[0][1]==():return a
 m.sort(key=lambda n:-sum(300 if b[t]%2==0 else 100 for t in n[1]))
 for n in m:
  p=b[n[0][0]];t=[b[x] for x in n[1]];P(b,n)
  try:s=-Q(b,1-w,-c,-a)
  finally:U(b,n,p,t)
  if s>=c:return c
  if s>a:a=s
 return a
def S(b,w,d,a,c,y):
 O[0]+=1
 if O[0]>L[0]:raise X
 if d==0:return Q(b,w,a,c)
 k=bytes(b)+bytes([w]);n=T.get(k)
 if n and n[0]>=d:
  if n[1]==0:return n[2]
  if n[1]==1 and n[2]>=c:return n[2]
  if n[1]==2 and n[2]<=a:return n[2]
 m=G(b,w)
 if not m:return-100000+y
 z=n[3]if n else 0
 if z:m.sort(key=lambda v:0 if v[0]==z else 1)
 else:m.sort(key=lambda v:-sum(300 if b[t]%2==0 else 100 for t in v[1]))
 e=-1000000;f=m[0][0];g=a
 for v in m:
  p=b[v[0][0]];t=[b[x] for x in v[1]];P(b,v)
  try:s=-S(b,1-w,d-1,-c,-g,y+1)
  finally:U(b,v,p,t)
  if s>e:e=s;f=v[0]
  if s>g:g=s
  if g>=c:break
 h=2 if e<=a else 1 if e>=c else 0
 if len(T)>300000:T.clear()
 T[k]=(d,h,e,f);return e
def H(b,w,o):
 if len(o)==1:return o[0]
 L[0]=20000 if sum(1 for p in b if p)>=20 else 40000 if sum(1 for p in b if p)>=12 else 80000
 O[0]=0;r=o[0]
 try:
  for d in range(1,13):
   S(b,w,d,-1000000,1000000,0);r=T[bytes(b)+bytes([w])][3]
 except X:pass
 return r
def Y(s):
 r=s>>2;return F[(s&3)*2+(r&1)]+str(r+1)
def K(n):
 r=int(n[1])-1;return r*4+((ord(n[0])-97)>>1)
def R(p):
 a,b,_=p.split();return[ ".bBwW".index(c) for c in a],b=="w"
def M(q,d):
 r=u.Request(E+q,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r)as x:return json.load(x)
 except Exception as e:sys.exit(str(e))
if __name__=="__main__":
 while 1:
  d=M("/game",{})
  if d["status"]=="done":break
  while d["status"]=="your_move":
   b,w=R(d["position"]);o=d["legal_moves"];n={}
   for h,k in G(b,w):n["".join(Y(s)for s in h)]=(h,k)
   a=[x for x in o if x in n]
   p=a[0]if not a else"".join(Y(s)for s in H(b,w,[n[x][0]for x in a]))
   if p not in o:p=a[0]
   d=M("/move",{"game":d["game"],"move":p})
