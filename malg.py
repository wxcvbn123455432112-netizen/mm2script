# malg.py : simplification des expressions
from mio import *
def gcd(a,b):
  while b:a,b=b,a%b
  return abs(a)
def isc(t):return t[0]=='n' or(t[0]=='/' and t[1][0]=='n' and t[2][0]=='n')
def pq(t):return (t[1],1) if t[0]=='n' else (t[1][1],t[2][1])
def fr(p,q):
  # fraction p/q reduite
  if q==0:raise ZeroDivisionError
  if type(p)==int and type(q)==int:
    g=gcd(p,q);p//=g;q//=g
    if q<0:p,q=-p,-q
    return N(p) if q==1 else ('/',N(p),N(q))
  return N(p/q)
def cf(t):
  # (coef constant, reste)
  if isc(t):return pq(t),None
  if t[0]=='m':
    (p,q),r=cf(t[1]);return (-p,q),r
  if t[0]=='*' and isc(t[1]):return pq(t[1]),t[2]
  return (1,1),t
def ng(t):return cf(t)[0][0]<0 or(t[0]=='/' and ng(t[1]))
def bs(t):return (t[1],t[2]) if t[0]=='^' else (t,1)
def fe(t):
  # t = r*e^u -> (r,e^u)
  if t[0]=='e':return N(1),t
  if t[0]=='*':
    if t[2][0]=='e':return t[1],t[2]
    r,E=fe(t[2])
    if E:return mul(t[1],r),E
  if t[0]=='m':
    r,E=fe(t[1])
    if E:return neg(r),E
  return t,None
def ex(u):return N(1) if isc(u) and pq(u)[0]==0 else ('e',u)
def neg(a):
  if isc(a):
    p,q=pq(a);return fr(-p,q)
  if a[0]=='m':return a[1]
  if a[0]=='*' and isc(a[1]):return mul(neg(a[1]),a[2])
  if a[0]=='/':return div(neg(a[1]),a[2])
  return ('m',a)
def tm(t,s):
  # termes d'une somme
  o=t[0]
  if o=='+':return tm(t[1],s)+tm(t[2],s)
  if o=='-':return tm(t[1],s)+tm(t[2],-s)
  if o=='m':return tm(t[1],-s)
  (p,q),r=cf(t);return [[fr(s*p,q),r]]
def add(a,b,s=1):
  L=[]
  for c,r in tm(a,1)+tm(b,s):
    for e in L:
      if e[1]==r:
        (p,q),(m,n)=pq(e[0]),pq(c);e[0]=fr(p*n+m*q,q*n);break
    else:L.append([c,r])
  T=[mul(c,r) if r else c for c,r in L if pq(c)[0]!=0]
  if not T:return N(0)
  if len(T)>1:
    F=[fe(t) for t in T];E=F[0][1];ok=E
    for f in F:ok=ok and f[1]==E
    if ok:
      z=N(0)
      for r,_ in F:z=add(z,r)
      return mul(z,E)
  t=T[0]
  for u in T[1:]:t=('-',t,neg(u)) if ng(u) else ('+',t,u)
  return t
def sub(a,b):return add(a,b,-1)
def mul(a,b):
  if isc(a) and isc(b):
    (p,q),(r,s)=pq(a),pq(b);return fr(p*r,q*s)
  if isc(b):a,b=b,a
  if isc(a):
    v=pq(a)
    if v[0]==0:return N(0)
    if v==(1,1):return b
  if a[0]=='/':return div(mul(a[1],b),a[2])
  if b[0]=='/':return div(mul(a,b[1]),b[2])
  if a[0]=='m':return neg(mul(a[1],b))
  if b[0]=='m':return neg(mul(a,b[1]))
  if isc(a):
    if pq(a)==(-1,1):return neg(b)
    if b[0]=='*' and isc(b[1]):return mul(mul(a,b[1]),b[2])
    return ('*',a,b)
  if b[0]=='*' and isc(b[1]):return mul(b[1],mul(a,b[2]))
  if a[0]=='*' and isc(a[1]):return mul(a[1],mul(a[2],b))
  b1,e1=bs(a);b2,e2=bs(b)
  if b1==b2:return pw(b1,e1+e2)
  if a[0]=='e':
    if b[0]=='e':return ex(add(a[1],b[1]))
    a,b=b,a
  return ('*',a,b)
def div(a,b):
  if a[0]=='/':return div(a[1],mul(a[2],b))
  if b[0]=='/':return div(mul(a,b[2]),b[1])
  (p,q),r=cf(a);(m,n),w=cf(b)
  p,q=pq(fr(p*n,q*m))
  if p==0:return N(0)
  if r and w:
    if r==w:r=w=None
    else:
      ra,Ea=fe(r);rb,Eb=fe(w)
      if Ea and Eb:
        d=sub(Ea[1],Eb[1])
        if ng(d):r,w=ra,mul(rb,ex(neg(d)))
        else:r,w=mul(ra,ex(d)),rb
      else:
        b1,e1=bs(r);b2,e2=bs(w)
        if b1==b2:
          d=e1-e2
          if d>0:r,w=pw(b1,d),None
          else:r,w=None,pw(b1,-d)
  u=mul(N(p),r) if r else N(p)
  v=mul(N(q),w) if w else N(q)
  if isc(v) and pq(v)==(1,1):return u
  return ('/',u,v)
def pw(a,n):
  if n==0:return N(1)
  if n<0:return div(N(1),pw(a,-n))
  if n==1:return a
  if isc(a):
    p,q=pq(a);return fr(p**n,q**n)
  o=a[0]
  if o=='^':return pw(a[1],a[2]*n)
  if o=='s' and n%2==0:return pw(a[1],n//2)
  if o=='e':return ex(mul(N(n),a[1]))
  if o=='m':return pw(a[1],n) if n%2==0 else neg(pw(a[1],n))
  if o=='*':return mul(pw(a[1],n),pw(a[2],n))
  return ('^',a,n)
def simp(t):
  o=t[0]
  if o in 'nx':return t
  if o=='m':return neg(simp(t[1]))
  if o=='s':
    u=simp(t[1])
    if u[0]=='n' and type(u[1])==int and u[1]>=0:
      r=int(sqrt(u[1])+.5)
      if r*r==u[1]:return N(r)
    return ('s',u)
  if o=='e':return ex(simp(t[1]))
  if o=='^':return pw(simp(t[1]),t[2])
  return {'+':add,'-':sub,'*':mul,'/':div}[o](simp(t[1]),simp(t[2]))
