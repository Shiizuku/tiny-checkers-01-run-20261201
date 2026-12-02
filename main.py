import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
I=10**9
NB=[[( (r+a)*4+(c+b-(r+a)%2)//2,a,b)for a,b in((1,1),(1,-1),(-1,1),(-1,-1))if 0<=r+a<8 and 0<=c+b<8]for i in range(32)for r,c in[(i//4,(i%4)*2+(i//4)%2)]]
A,K=[[ord(c)-35 for c in s]for s in("#%%#'++'+11+19919CC9COOCO]]O####","#%%#%))%)--)-11-155159959==9=AA=")]
T={};L={};H=[0]*2048;n=0
class X(Exception):pass
def P(s):
 w,v,c=s.split();m=".bBwW".index;return[[m(x)for x in w],1 if v=="b" else-1,int(c)]
def C(b,s):
 o=[];f=(3,4)if s>0 else(1,2);Y=[((1,1),(1,-1),(-1,1),(-1,-1)),((1,1),(1,-1)),((-1,1),(-1,-1))]
 def J(q,p,a,d):
  k=p in(2,4);D=Y[0 if k else(1 if s>0 else 2)];m=0
  for t,r,z in NB[q]:
   if(r,z)not in D or b[t]not in f:continue
   l,c=(t//4)+r,(t%4)*2+(t//4)%2+z
   if not(0<=l<8 and 0<=c<8):continue
   g=l*4+(c-l%2)//2
   if b[g]:continue
   y=b[t];b[t]=0;b[q]=0;w=(not k)and((s>0 and l==7)or(s<0 and l==0));b[g]=p+(1 if w else 0)
   if w:o.append((a+(g,),d+(t,)))
   else:J(g,b[g],a+(g,),d+(t,))
   b[t]=y;b[q]=p;b[g]=0;m=1
  if not m and d:o.append((a,d))
 for x in range(32):
  p=b[x]
  if p and(p<3)==(s>0):J(x,p,(x,),())
 return o
def G(b,s):
 c=C(b,s)
 if c:return c
 o=[];f=s
 for x in range(32):
  p=b[x]
  if not p or(p<3)!=(s>0):continue
  for t,r,z in NB[x]:
   if p%2 and r!=f:continue
   if not b[t]:o.append(((x,t),()))
 return o
def V(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p:s+=100+A[i]if p==1 else 200+K[i]if p==2 else-100-A[31-i]if p==3 else-200-K[31-i];n+=1;s+=6*(i<4 and p==1)-6*(i>27 and p==3)
 if n<12:s+=s*(12-n)//24
 return s
def M(b,v):
 a,d=v;p=b[a[0]];b[a[0]]=0
 for c in d:b[c]=0
 p+=(a[-1]>27 and p==1)or(a[-1]<4 and p==3)
 b[a[-1]]=p
def W(b,v,p,t):
 a,d=v;b[a[-1]]=0;b[a[0]]=p
 for c,x in zip(d,t):b[c]=x
def O(b,v,t,y=0,s=1):
 def k(m):
  a,d=m;z=sum(200 if b[c]in(2,4)else 100 for c in d)
  if b[a[0]]in(1,3):
   if(b[a[0]]==1 and a[-1]>27)or(b[a[0]]==3 and a[-1]<4):z+=40
  if not d:z+=30*(L.get(y)==(a[0],a[-1]))+H[(0 if s>0 else 1024)+a[0]*32+a[-1]]//64
  return-z
 v=sorted(v,key=k)
 if t and t in v:v.remove(t);v.insert(0,t)
 return v
def Q(b,s,a,e,c):
 global n;n+=1
 if n>12000:raise X
 if c>=40:return 0
 w=s*V(b)
 if w>=e:return e
 if w>a:a=w
 v=G(b,s);d=[m for m in v if m[1]]or[m for m in v if(b[m[0][0]]==1 and m[0][-1]>27)or(b[m[0][0]]==3 and m[0][-1]<4)]
 for m in O(b,d,None,0,s):
  p=b[m[0][0]];t=[b[x]for x in m[1]];M(b,m)
  try:z=-Q(b,-s,-e,-a,0)
  finally:W(b,m,p,t)
  if z>=e:return e
  if z>a:a=z
 return a
def S(b,s,d,a,e,y,c):
 global n;n+=1
 if n>12000:raise X
 if c>=40:return 0
 k=(bytes(b),s,c//10);t=T.get(k);m=t[3]if t else None
 if t and t[0]>=d and(t[1]==0 or(t[1]==1 and t[2]>=e)or(t[1]==2 and t[2]<=a)):return t[2]
 v=G(b,s)
 if not v:return-100000+y
 if d<=0:return Q(b,s,a,e,c)
 v=O(b,v,m,y,s);B=-I;f=v[0];o=a
 for j,m in enumerate(v):
  p=b[m[0][0]];t=[b[x]for x in m[1]];M(b,m)
  try:
   if d>=3 and j>=3 and not m[1]:
    z=-S(b,-s,d-2,-e,-a,y+1,c+1)
    if z>a:z=-S(b,-s,d-1,-e,-a,y+1,c+1)
   else:z=-S(b,-s,d-1,-e,-a,y+1,0 if m[1]else c+1)
  finally:W(b,m,p,t)
  if z>B:B,f=z,m
  if z>a:a=z
  if a>=e:
   if not m[1]:L[y]=(m[0][0],m[0][-1]);H[(0 if s>0 else 1024)+m[0][0]*32+m[0][-1]]+=d*d
   break
 T[k]=(d,2 if B<=o else(1 if B>=e else 0),B,f);return B
def R(b,s,c):
 global n;n=0;v=G(b,s)
 if len(v)==1:return v[0]
 f=v[0]
 try:
  d=1
  while d<=40:
   a=-I;e=I;z=None
   for m in O(b,list(v),f,0,s):
    p=b[m[0][0]];t=[b[x]for x in m[1]];M(b,m)
    try:x=-S(b,-s,d-1,-e,-a,1,0 if m[1]else c+1)
    finally:W(b,m,p,t)
    if z is None or x>z[0]:z=(x,m)
    if x>a:a=x
   if z:f=z[1]
   d+=1
 except X:pass
 return f
def p(a,d):
 q=u.Request(U+a,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except Exception:return{"status":"error"}
while(g:=p("/game",{}))["status"]!="done":
 while g["status"]=="your_move":
  b,s,c=P(g["position"]);m=R(b,s,c);v="".join("abcdefgh"[(i%4)*2+(i//4)%2]+str(i//4+1)for i in m[0]);y=g["game"];h=p("/move",{"game":y,"move":v})
  if h["status"]=="error":h=p("/move",{"game":y,"move":g["legal_moves"][0]})
  g=h
