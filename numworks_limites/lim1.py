# lim1.py - PARTIE 1/12
# Rationnels exacts ('n',p,q), Expressions (tuples)
from math import sqrt as fsq,exp as fex,log as flog,sin as fsin,cos as fcos,tan as ftan,pi as fpi
class Err(Exception):pass   # erreur de saisie
class Undef(Exception):pass # valeur non definie
# --- Rationnels exacts ('n',p,q) ---
def gcd(a,b):
 while b:a,b=b,a%b
 return abs(a)
def N(p,q=1):
 if q<0:p,q=-p,-q
 g=gcd(p,q) or 1
 return ('n',p//g,q//g)
Z=N(0);ONE=N(1);X=('x',);PI=('pi',)
def isz(e):return e==Z
def radd(a,b):return N(a[1]*b[2]+b[1]*a[2],a[2]*b[2])
def rmul(a,b):return N(a[1]*b[1],a[2]*b[2])
def rinv(a):
 if a[1]==0:raise Undef
 return N(a[2],a[1])
def isq(n):  # racine entiere exacte ou -1
 r=int(fsq(n)+.5)
 for k in(r-1,r,r+1):
  if k>=0 and k*k==n:return k
 return -1
def rroot(a):  # racine carree exacte d'un rationnel
 p=isq(a[1]);q=isq(a[2])
 return N(p,q) if p>=0 and q>=0 else None
# --- Expressions (tuples) ---
# ('n',p,q) ('x',) ('pi',) ('~',a)
# ('+',a,b) ('-',a,b) ('*',a,b)
# ('/',a,b) ('^',a,b) ('f',nom,a)
def isc(e):  # constante (sans x) ?
 t=e[0]
 if t=='x':return False
 if t in('n','pi'):return True
 if t=='~':return isc(e[1])
 if t=='f':return isc(e[2])
 return isc(e[1]) and isc(e[2])
def ev(e,x=0.0):  # valeur approchee
 t=e[0]
 if t=='n':return e[1]/e[2]
 if t=='x':return x
 if t=='pi':return fpi
 if t=='~':return -ev(e[1],x)
 if t=='f':
  v=ev(e[2],x);f=e[1]
  if f=='sqrt':
   if v<0:raise ValueError
   return fsq(v)
  if f=='exp':return fex(v)
  if f=='ln':return flog(v)
  if f=='sin':return fsin(v)
  if f=='cos':return fcos(v)
  if f=='tan':return ftan(v)
  return abs(v)
 a=ev(e[1],x);b=ev(e[2],x)
 if t=='+':return a+b
 if t=='-':return a-b
 if t=='*':return a*b
 if t=='/':return a/b
 if a<0 and b!=int(b):raise ValueError
 return a**b
def sg(c):  # signe d'une constante
 if c[0]=='n':return (c[1]>0)-(c[1]<0)
 v=ev(c)
 if abs(v)<1e-12:raise Undef
 return 1 if v>0 else -1
# Constructeurs qui simplifient
# exactement les constantes.
def neg(a):
 if a[0]=='n':return N(-a[1],a[2])
 if a[0]=='~':return a[1]
 return ('~',a)
def add(a,b):
 if a[0]=='n':
  if b[0]=='n':return radd(a,b)
  if a==Z:return b
  if a[1]<0:return ('-',b,neg(a))
 if b==Z:return a
 if b[0]=='~':return ('-',a,b[1])
 if b[0]=='n' and b[1]<0:return ('-',a,neg(b))
 if a[0]=='~':return ('-',b,a[1])
 return ('+',a,b)
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 if a[0]=='n':
  if b[0]=='n':return rmul(a,b)
  if a==Z:return Z
  if a==ONE:return b
  if a[1]<0:return neg(mul(N(-a[1],a[2]),b))
 elif b[0]=='n':return mul(b,a)
 if a[0]=='~':return neg(mul(a[1],b))
 if b[0]=='~':return neg(mul(a,b[1]))
 if a[0]=='/' and a[1]==ONE:return div(b,a[2])
 if b[0]=='/' and b[1]==ONE:return div(a,b[2])
 return ('*',a,b)
def div(a,b):
 if b[0]=='n':
  if a[0]=='n':return rmul(a,rinv(b))
  if b[1]==0:raise Undef
  if b==ONE:return a
  if b[1]<0:return neg(div(a,neg(b)))
 if a==Z:return Z
 if a[0]=='~':return neg(div(a[1],b))
 if b[0]=='~':return neg(div(a,b[1]))
 return ('/',a,b)
E=('f','exp',ONE)
def fn(f,a):
 if a[0]=='f':
  if f=='ln' and a[1]=='exp':return a[2]
  if f=='exp' and a[1]=='ln' and isc(a):return a[2]
 if not isc(a):return ('f',f,a)
 if a[0]=='n':
  if f=='abs':return N(abs(a[1]),a[2])
  if f=='sqrt':
   if a[1]<0:raise Undef
   r=rroot(a)
   if r:return r
  if a==Z:
   if f in('exp','cos'):return ONE
   if f in('sin','tan'):return Z
  if a==ONE and f=='ln':return Z
 if a==E and f=='ln':return ONE
 v=ev(a)
 if f=='ln' and v<=0 or f=='sqrt' and v<0:raise Undef
 if f=='tan' and abs(fcos(v))<1e-12:raise Undef
 if f=='abs':return a if sg(a)>0 else neg(a)
 return ('f',f,a)
def pw(a,b):
 if b[0]=='n':
  if b==ONE:return a
  if b==Z:return ONE
  if a==Z and b[1]>0:return Z
  if a[0]=='n':
   if b[2]==1:
    n=b[1]
    if n<0:return rinv(pw(a,N(-n)))
    return N(a[1]**n,a[2]**n)
   if a[1]<0:raise Undef
   if b[2]==2:
    r=rroot(a)
    if r:return pw(r,N(b[1]))
  elif isc(a) and b[2]!=1 and sg(a)<0:raise Undef
 if a==E:return fn('exp',b)
 if a[0]=='f' and a[1]=='exp':return fn('exp',mul(a[2],b))
 return ('^',a,b)
