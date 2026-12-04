# lim11.py - PARTIE 11/12
# Produit 0 x inf -> quotient, ln(a)-ln(b) = ln(a/b)
from lim1 import ONE,div,fn,isz,mul,neg,pw,sg
from lim2 import pr,subst
from lim3 import F,G,S,Side,smq,st,xa,zr
from lim4 import MET,lim,ql
from lim5 import lab
from lim10 import der
def mder(e,k,d):
 P=G[0]
 if P[0]!='F' or e[0]!='/':return None
 a=P[1];n,q=e[1],e[2];A=pr(a)
 if not(isz(subst(n,a)) and isz(subst(q,a))):return None
 dn=der(n);dq=der(q);va=subst(dn,a);vb=subst(dq,a)
 if sg(vb)==0:return None
 r=div(va,vb);h='(x-'+A+')' if a[1]>=0 else '('+pr(xa(a))+')'
 st('Nombre dérivé : u = '+pr(n)+' et v = '+pr(q)+' s\'annulent en '+A+'. Pour x != '+A+' :\nu/v = [(u(x)-u('+A+'))/'+h+'] / [(v(x)-v('+A+'))/'+h+']')
 st("u'(x) = "+pr(dn)+"\nu'("+A+") = "+pr(va)+"\nv'(x) = "+pr(dq)+"\nv'("+A+") = "+pr(vb))
 st("Ces taux d'accroissement tendent vers u'("+A+") et v'("+A+") != 0, donc\nlim = "+pr(va,2)+'/'+pr(vb,3)+' = '+pr(r))
 return F(r,0)
MET.append(mder)
# --- Produit 0 x inf -> quotient ---
def inv(a):
 if a[0]=='/':return a[2] if a[1]==ONE else div(a[2],a[1])
 if a[0]=='^' and a[2][0]=='n':return pw(a[1],neg(a[2]))
 return div(ONE,a)
def mprod(e,k,d):
 if e[0]!='*':return None
 a,b=e[1],e[2]
 if zr(ql(a)):a,b=b,a
 for ne in(div(b,inv(a)),div(a,inv(b))):
  n=len(S)
  try:
   st('On écrit le produit comme un quotient :\n'+lab(e)+' = '+pr(ne))
   return lim(ne,d)
  except Side:raise
  except Exception:del S[n:]
 return None
MET.append(mprod)
# --- ln(a)-ln(b) = ln(a/b) ---
def mln(e,k,d):
 t=e[0]
 if t not in('+','-'):return None
 a,b=e[1],e[2]
 if not(a[0]==b[0]=='f' and a[1]==b[1]=='ln'):return None
 ne=fn('ln',smq(div(a[2],b[2]) if t=='-' else mul(a[2],b[2])))
 st('Propriété de ln :\n'+pr(e)+' = '+pr(ne))
 return lim(ne,d)
MET.append(mln)
