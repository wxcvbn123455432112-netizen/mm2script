# lim7.py - PARTIE 7/12
# Terme preponderant
from lim1 import N,ONE,X,Z,div,fn,isc,isz,mul,neg,pw,radd,rmul,sg
from lim2 import topoly
from lim3 import F,G,Unk,inf,nf
from lim5 import msq
# --- Terme preponderant ---
# Un terme : (C,D,p,k,q) =
# C.x^p.e^(kx).ln(x)^q ; D = coeff
# affiche (peut contenir une racine).
def rsub(a,b):return radd(a,neg(b))
def mm(a,b):return (mul(a[0],b[0]),mul(a[1],b[1]),radd(a[2],b[2]),radd(a[3],b[3]),radd(a[4],b[4]))
def mdv(a,b):return (div(a[0],b[0]),div(a[1],b[1]),rsub(a[2],b[2]),rsub(a[3],b[3]),rsub(a[4],b[4]))
def mng(a):return (neg(a[0]),neg(a[1]))+a[2:]
def dpt():
 P=G[0]
 return P in('P','M') or (P[0]=='F' and isz(P[1]) and P[2]==1)
def mono(e):
 if isc(e):return (e,e,Z,Z,Z)
 t=e[0]
 if t=='x':return (ONE,ONE,ONE,Z,Z)
 if t=='~':
  m=mono(e[1]);return m and mng(m)
 if t in('*','/'):
  a=mono(e[1])
  if not a:return None
  b=mono(e[2])
  if not b:return None
  return mm(a,b) if t=='*' else mdv(a,b)
 if t=='^' and e[2][0]=='n':
  a=mono(e[1]);n=e[2]
  if not a or n[2]!=1 and sg(a[0])<0:return None
  return (pw(a[0],n),pw(a[1],n),rmul(a[2],n),rmul(a[3],n),rmul(a[4],n))
 if t!='f':return None
 f=e[1];u=e[2]
 if f=='exp':
  p=topoly(u)
  if p and len(p)==2:
   c=fn('exp',p[0]);return (c,c,Z,p[1],Z)
 elif f=='ln' and u==X:return (ONE,ONE,Z,Z,ONE)
 elif f=='sqrt':
  return mono(('^',u,N(1,2))) or msq(u)
 return None
def msum(e):  # somme de termes
 p=topoly(e)
 if p:return [(p[i],p[i],N(i),Z,Z) for i in range(len(p)) if p[i]!=Z]
 t=e[0]
 if t in('+','-'):
  a=msum(e[1])
  if a is None:return None
  b=msum(e[2])
  if b is None:return None
  if t=='-':b=[mng(m) for m in b]
  return a+b
 if t=='~':
  a=msum(e[1]);return a and [mng(m) for m in a]
 if t=='*':
  a=msum(e[1]);b=a and msum(e[2])
  if not b or len(a)*len(b)>12:return None
  return [mm(x,y) for x in a for y in b]
 if t=='/':
  b=mono(e[2]);a=b and msum(e[1])
  return a and [mdv(x,b) for x in a]
 m=mono(e)
 return m and [m]
def key(m):  # ordre de grandeur
 P=G[0];p,k,q=m[2],m[3],m[4]
 if P=='P':return (nf(k),nf(p),nf(q))
 if P=='M':
  if q!=Z or p[2]!=1:raise Unk
  return (-nf(k),nf(p))
 if q[2]!=1:raise Unk
 return (-nf(p),nf(q))
def mlim(m):  # limite d'un terme
 K=key(m);g=sg(m[0]);P=G[0]
 if P=='M' and m[2][1]%2:g=-g
 if P[0]=='F' and m[4][1]%2:g=-g
 for v in K:
  if v>0:return inf(g)
  if v<0:return F(Z,g)
 return F(m[0],0)
