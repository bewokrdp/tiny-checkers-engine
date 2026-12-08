import json,os,sys,urllib.request as u
W=os.environ.get("MAKEFUN_ENV_URL")or sys.exit()
F="abcdefgh"
N=[F[(i%4)*2+(i//4)%2]+str(i//4+1)for i in range(32)]
M=4294967295;V=16843009;h=2155905152;E=252645135;O=4042322160;U=4026531840
A=lambda x:((x&E&~h)<<4|(x&O&~h)<<5)&M
B=lambda x:((x&E&~V)<<3|(x&O&~V)<<4)&M
C=lambda x:((x&E&~h)>>4|(x&O&~h)>>3)
D=lambda x:((x&E&~V)>>5|(x&O&~V)>>4)
S=(A,B,C,D);T=(D,C,B,A)
P=[0,3,7,12,18,25,34,0]
Y=[P[i//4]for i in range(32)]
Z=[P[7-i//4]for i in range(32)]
K=[2 if 2<=i//4<=5 and 2<=(i%4)*2+(i//4)%2<=5 else 0 for i in range(32)]
def b(x):
 while x:
  y=x&-x;yield y.bit_length()-1;x^=y
def v(a,b2,c,d,s):
 e=0
 for i in b(a):e+=100+Y[i]
 for i in b(b2):e+=300+K[i]
 for i in b(c):e-=100+Z[i]
 for i in b(d):e-=300+K[i]
 e+=4*(a&15).bit_count()-4*(c>>28).bit_count()
 e+=e*(32-(a|b2|c|d).bit_count())//48
 return e if s==0 else-e
def J(L,s,q,k,t,v,r):
 o=2*s;e=2-2*s;n=L[e]|L[e+1];y=~(L[0]|L[1]|L[2]|L[3])&M;g=1<<q;w=0
 for i in range(4)if k else range(2)if s==0 else range(2,4):
  z=S[i](g)&n
  if z:
   for j in b(S[i](z)&y):
    w=1;h=1<<j;Q=L[:];Q[e if z&Q[e]else e+1]^=z;cv=v+(300 if z&(L[1]|L[3])else 100)
    if k:Q[o+1]^=g|h
    else:
     Q[o]^=g
     if h&(U if s==0 else 15):
      Q[o+1]|=h;r.append((Q[0],Q[1],Q[2],Q[3],"".join(N[x]for x in t)+N[j],cv,1));continue
     Q[o]|=h
    J(Q,s,j,k,t+(j,),cv,r)
 if not w and len(t)>1:r.append((L[0],L[1],L[2],L[3],"".join(N[x]for x in t),v,1))
def qm(L,s,g,j,k):
 Q=L[:];o=2*s;h=1<<j;p=1<<g
 if k:Q[o+1]^=p|h
 else:
  Q[o]^=p
  if h&(U if s==0 else 15):Q[o+1]|=h
  else:Q[o]|=h
 return(Q[0],Q[1],Q[2],Q[3],N[g]+N[j],0,0)
def H(a,b2,c,d,s):
 L=[a,b2,c,d];o=2*s;e=2-2*s;y=~(a|b2|c|d)&M;n=L[e]|L[e+1];r=[];u=L[o]|L[o+1]
 if (S[0](S[0](u)&n)|S[1](S[1](u)&n)|S[2](S[2](u)&n)|S[3](S[3](u)&n))&y:
  for q in b(u):J(L,s,q,L[o+1]>>q&1,(q,),0,r)
 return r
def G(a,b2,c,d,s):
 L=[a,b2,c,d];o=2*s;r=H(a,b2,c,d,s)
 if r:return r
 y=~(a|b2|c|d)&M
 for i in range(2)if s==0 else range(2,4):
  for j in b(S[i](L[o])&y):r.append(qm(L,s,T[i](1<<j).bit_length()-1,j,0))
 for i in range(4):
  for j in b(S[i](L[o+1])&y):r.append(qm(L,s,T[i](1<<j).bit_length()-1,j,1))
 return r
TT={};ND=[0];BG=20000;KL=[0]*64
class X(Exception):pass
def Q(a,b2,c,d,s,q,al,be,pl):
 ND[0]+=1
 if ND[0]>BG:raise X
 if q>=40:return 0
 z=v(a,b2,c,d,s)
 if z>=be:return be
 if z>al:al=z
 m=H(a,b2,c,d,s)
 if not m:
  z=G(a,b2,c,d,s)
  if not z:return-99999+pl
  return al
 m.sort(key=lambda x:-x[5])
 for x in m:
  z=-Q(x[0],x[1],x[2],x[3],1-s,0,-be,-al,pl+1)
  if z>=be:return be
  if z>al:al=z
 return al
def F(a,b2,c,d,s,q,dp,al,be,pl):
 ND[0]+=1
 if ND[0]>BG:raise X
 if q>=40:return 0
 if dp<=0:return Q(a,b2,c,d,s,q,al,be,pl)
 k=(a,b2,c,d,s);e=TT.get(k)
 if e and e[0]>=dp:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==2 and e[2]<=al:return e[2]
 m=G(a,b2,c,d,s)
 if not m:return-99999+pl
 m.sort(key=lambda x:(x[4]!=(e[3]if e else 0),x[4]!=KL[pl],-x[5]))
 bs=-10**9;bm=None;aa=al
 for x in m:
  z=-F(x[0],x[1],x[2],x[3],1-s,0 if x[6]else q+1,dp-1,-be,-aa,pl+1)
  if z>bs:bs=z;bm=x[4]
  if z>aa:aa=z
  if aa>=be:
   if not x[6]:KL[pl]=x[4]
   break
 if len(TT)>300000:TT.clear()
 TT[k]=(dp,1 if bs>=be else 2 if bs<=al else 0,bs,bm)
 return bs
def R(a,b2,c,d,s,q):
 m=G(a,b2,c,d,s)
 if len(m)==1:return m[0][4]
 m.sort(key=lambda x:-x[5]);ND[0]=0;bs=m[0][4];dp=1
 try:
  while 1:
   bb=-10**9;cu=None
   for x in m:
    z=-F(x[0],x[1],x[2],x[3],1-s,0 if x[6]else q+1,dp-1,-10**9,-bb,1)
    if z>bb:bb=z;cu=x[4]
   bs=cu;dp+=1
 except X:pass
 return bs
def P(p,y):
 q=u.Request(W+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except u.HTTPError as e:sys.exit(p+str(e.code))
def p(t):
 w=t.split();L=[0,0,0,0]
 for i,ch in enumerate(w[0]):
  if ch!='.':L['bBwW'.index(ch)]|=1<<i
 return L[0],L[1],L[2],L[3],0 if w[1]=='b' else 1,int(w[2])
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  a,b2,c,d,s,q=p(g["position"]);g=P("/move",{"game":g["game"],"move":R(a,b2,c,d,s,q)})
