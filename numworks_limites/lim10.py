# lim10.py - PARTIE 10/12
# Limites usuelles, Nombre derive
from lim1 import N,ONE,Z,add,div,fn,isc,mul,neg,pw,sub
from lim2 import pr
from lim3 import F,smq,st
from lim4 import MET,ldiv,lim,lmul,ql
from lim5 import lab
# --- Limites usuelles ---
def usu(t):  # (u,K,valeur,X->,texte)
 T=t[0]
 if T=='f':
  u=t[2]
  if t[1] in('sin','tan'):return (u,u,ONE,Z,t[1]+'(X)/X → 1 quand X → 0')
  if t[1]=='ln':return (u,smq(sub(u,ONE)),ONE,ONE,'ln(X)/(X-1) → 1 quand X → 1')
 if T=='-':
  a,b=t[1],t[2]
  if b==ONE and a[0]=='f':
   u=a[2]
   if a[1]=='exp':return (u,u,ONE,Z,'(e^X-1)/X → 1 quand X → 0')
   if a[1]=='cos':return (u,pw(u,N(2)),N(-1,2),Z,'(1-cos X)/X^2 → 1/2 quand X → 0')
  if a==ONE and b[0]=='f':
   u=b[2]
   if b[1]=='exp':return (u,u,N(-1),Z,'(e^X-1)/X → 1 quand X → 0')
   if b[1]=='cos':return (u,pw(u,N(2)),N(1,2),Z,'(1-cos X)/X^2 → 1/2 quand X → 0')
 return None
def musu(e,k,d):
 if e[0]!='/':return None
 for w in(0,1):
  t=e[1+w];r=usu(t)
  if not r:continue
  u,K,v,c,tx=r;U=ql(u)
  if U[0]!='F' or U[1]!=c:continue
  o=div(t,K);R=smq(div(e[1],K) if w else div(K,e[2]))
  x='['+pr(R)+'] / ['+pr(o)+']' if w else '['+pr(o)+'] × ['+pr(R)+']'
  if R[0]=='n':x=pr(mul(R,o))
  st('Limite usuelle : '+tx+'.\nIci X = '+pr(u)+' → '+pr(c)+', donc\nlim '+pr(o,2)+' = '+pr(v)+('' if R==ONE else '\nOn écrit '+lab(e)+' = '+x))
  if R==ONE:return F(v,0)
  L=lim(R,d+1)
  return ldiv(L,F(v,2)) if w else lmul(F(v,2),L)
 return None
MET.append(musu)
# --- Nombre derive ---
def der(e):  # derivee
 if isc(e):return Z
 t=e[0]
 if t=='x':return ONE
 if t=='~':return neg(der(e[1]))
 if t=='f':
  f=e[1];u=e[2]
  if f=='sqrt':r=div(ONE,mul(N(2),e))
  elif f=='exp':r=e
  elif f=='ln':r=div(ONE,u)
  elif f=='sin':r=fn('cos',u)
  elif f=='cos':r=neg(fn('sin',u))
  elif f=='tan':r=add(ONE,pw(e,N(2)))
  else:r=div(u,e)
  return mul(der(u),r)
 a,b=e[1],e[2];da=der(a);db=der(b)
 if t=='+':return add(da,db)
 if t=='-':return sub(da,db)
 if t=='*':return add(mul(da,b),mul(a,db))
 if t=='/':return div(sub(mul(da,b),mul(a,db)),pw(b,N(2)))
 if isc(b):return mul(mul(b,pw(a,sub(b,ONE))),da)
 return der(fn('exp',mul(b,fn('ln',a))))
