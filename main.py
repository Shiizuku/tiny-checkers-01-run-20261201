import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
I=10**9
JM=[[(((r+a)*4+(c+b-(r+a)%2)//2),((r+2*a)*4+(c+2*b-(r+2*a)%2)//2)if 0<=r+2*a<8 and 0<=c+2*b<8 else-1,a)for a,b in((1,1),(1,-1),(-1,1),(-1,-1))if 0<=r+a<8 and 0<=c+b<8]for i in range(32)for r,c in[(i//4,(i%4)*2+(i//4)%2)]]
A,K=[[ord(c)-35 for c in s]for s in("#%%#'++'+11+19919CC9COOCO]]O####","#%%#%))%)--)-11-155159959==9=AA=")]
VV=[[0,100+A[i]+6*(i<4),200+K[i],-100-A[31-i]-6*(i>27),-200-K[31-i]]for i in range(32)]
T={};L={};H=[0]*2048;D=20000
class X(Exception):pass
def P(s):
 w,v,c=s.split();global E,N;b=list(map(".bBwW".index,w));E=sum(VV[i][b[i]]for i in range(32));N=32-b.count(0);return[b,2*(v=="b")-1,int(c)]
def C(b,s):
 o=[]
 def J(q,p,a,d):
  k=p%2==0;m=0
  for t,g,r in JM[q]:
   if g<0 or b[g]:continue
   y=b[t]
   if not y or(y<3)==(s>0)or(not k and r!=s):continue
   b[t]=0;b[q]=0;w=not k and(g>27 if s>0 else g<4);b[g]=p+(1 if w else 0)
   if w:o.append((a+(g,),d+(t,)))
   else:J(g,p,a+(g,),d+(t,))
   b[t]=y;b[q]=p;b[g]=0;m=1
  if not m and d:o.append((a,d))
 for x in range(32):
  p=b[x]
  if p and(p<3)==(s>0):J(x,p,(x,),())
 return o
def G(b,s):
 c=C(b,s)
 if c:return c
 o=[]
 for x in range(32):
  p=b[x]
  if p and(p<3)==(s>0):
   for t,g,r in JM[x]:
    if not b[t]and not(p%2 and r!=s):o.append(((x,t),()))
 return o
def V(b):
 s=E
 if N<12:s+=s*(12-N)//24
 return s
def M(b,v):
 global E,N
 a,d=v;p=b[a[0]];b[a[0]]=0;E-=VV[a[0]][p]
 for c in d:E-=VV[c][b[c]];b[c]=0
 N-=len(d);p+=p%2 and(a[-1]>27 if p==1 else a[-1]<4);b[a[-1]]=p;E+=VV[a[-1]][p]
def W(b,v,p,t):
 global E,N
 a,d=v;E-=VV[a[-1]][b[a[-1]]];b[a[-1]]=0;b[a[0]]=p;E+=VV[a[0]][p]
 for c,x in zip(d,t):b[c]=x;E+=VV[c][x]
 N+=len(d)
def O(b,v,t,y=0,s=1):
 def k(m):
  a,d=m;z=0
  for c in d:z+=100+100*(b[c]%2==0)
  p=b[a[0]]
  if p%2 and(a[-1]>27)==(p==1)and(a[-1]<4 or a[-1]>27):z+=40
  if not d:z+=30*(L.get(y)==(a[0],a[-1]))+H[(s<0)*1024+a[0]*32+a[-1]]//64
  return-z
 if len(v)>1:v.sort(key=k)
 if t and t in v:v.remove(t);v.insert(0,t)
 return v
def Q(b,s,a,e,c,v=None):
 global n;n+=1
 if n>D:raise X
 w=s*V(b)
 if c>=40:return-15 if w>25 else 15 if w<-25 else 0
 if w>=e:return e
 if w>a:a=w
 if v is None:v=G(b,s)
 d=v if v and v[0][1]else[m for m in v if(b[m[0][0]]==1 and m[0][-1]>27)or(b[m[0][0]]==3 and m[0][-1]<4)]
 for m in O(b,d,None,0,s):
  p=b[m[0][0]];t=[b[x]for x in m[1]];M(b,m)
  try:z=-Q(b,-s,-e,-a,0)
  finally:W(b,m,p,t)
  if z>=e:return e
  if z>a:a=z
 return a
def S(b,s,d,a,e,y,c):
 global n;n+=1
 if n>D:raise X
 if c>=40:return 0
 k=(bytes(b),s,c//10);t=T.get(k);m=t[3]if t else None
 if t and t[0]>=d and(t[1]==0 or(t[1]==1 and t[2]>=e)or(t[1]==2 and t[2]<=a)):return t[2]
 v=G(b,s)
 if not v:return-100000+y
 if d<=0:return Q(b,s,a,e,c,v)
 v=O(b,v,m,y,s);B=-I;f=v[0];o=a
 for j,m in enumerate(v):
  p=b[m[0][0]];t=[b[x]for x in m[1]];M(b,m);nc=(c+1)*(not m[1])
  try:
   if j==0:z=-S(b,-s,d-1,-e,-a,y+1,nc)
   else:
    z=-S(b,-s,d-2 if d>=3 and j>=3 and not m[1]else d-1,-a-1,-a,y+1,nc)
    if a<z<e:z=-S(b,-s,d-1,-e,-a,y+1,nc)
  finally:W(b,m,p,t)
  if z>B:B,f=z,m
  if z>a:a=z
  if a>=e:
   if not m[1]:L[y]=(m[0][0],m[0][-1]);H[(s<0)*1024+m[0][0]*32+m[0][-1]]+=d*d
   break
 T[k]=(d,(B<=o)*2+(B>=e),B,f);return B
def R(b,s,c):
 global n;n=0
 if len(T)>9e4:T.clear()
 v=G(b,s)
 if len(v)==1:return v[0]
 f=v[0]
 try:
  for d in range(1,41):
   a=-I;e=I;z=None
   for m in O(b,v,f,0,s):
    p=b[m[0][0]];t=[b[x]for x in m[1]];M(b,m)
    try:x=-S(b,-s,d-1,-e,-a,1,(c+1)*(not m[1]))
    finally:W(b,m,p,t)
    if z is None or x>z[0]:z=(x,m)
    if x>a:a=x
   if z:f=z[1]
 except X:pass
 return f
def p(a,d):
 q=u.Request(U+a,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except Exception:return{"status":"error"}
while(g:=p("/game",{}))["status"]!="done":
 while g["status"]=="your_move":
  b,s,c=P(g["position"]);m=R(b,s,c);v="".join(chr(97+(i%4)*2+(i//4)%2)+chr(49+i//4)for i in m[0]);h=p("/move",{"game":g["game"],"move":v})
  if h["status"]=="error":h=p("/move",{"game":g["game"],"move":g["legal_moves"][0]})
  g=h
