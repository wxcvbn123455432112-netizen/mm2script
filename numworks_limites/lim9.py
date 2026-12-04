# lim9.py - PARTIE 9/12
# Simplification par (x-a), Valeur absolue
from lim1 import N,ONE,add,div,fn,isz,neg,pw,sg,sub
from lim2 import OPS,pmul,pr,topoly
from lim3 import G,Side,Unk,gi,isi,mult,pdiv1,ptree,smq,st,xa,zr
from lim4 import MET,fac,lim,prd,ql
from lim5 import lab
from lim8 import hsq,nts,sq2
def smp(e):
 p=topoly(e);return ptree(p) if p else e
def mconj(e,k,d):
 if e[0]=='/':A=fac(e[1]);B=fac(e[2])
 else:A=fac(e);B=[]
 for w in(0,1):
  L=(A,B)[w]
  for i in range(len(L)):
   t=L[i]
   if t[0] not in('+','-') or not(hsq(t[1]) or hsq(t[2])):continue
   c=(sub if t[0]=='+' else add)(t[1],t[2])
   n=smq(sub(sq2(t[1]),sq2(t[2])))
   if zr(ql(c)):return None
   R=L[:i]+L[i+1:]
   if w:ne=div(prd(A+[c]),prd([n]+R))
   else:ne=div(prd([n]+R),prd(B+[c]))
   st('On multiplie et on divise par la quantité conjuguée '+pr(c)+' :\n('+pr(t)+')('+pr(c)+') = '+pr(n)+'\nDonc '+lab(e)+' = '+pr(ne))
   return lim(ne,d)
 return None
MET.append(mconj)
# --- Simplification par (x-a) ---
def spl(L):
 p=[ONE];r=[]
 for f in L:
  q=topoly(f)
  if q and len(q)>1:p=pmul(p,q)
  else:r.append(f)
 return p,r
def mfact(e,k,d):
 P=G[0]
 if P[0]!='F' or e[0]!='/':return None
 a=P[1];p,r=spl(fac(e[1]));q,s=spl(fac(e[2]))
 m=min(mult(p,a)[0],mult(q,a)[0])
 if m<1:return None
 f=xa(a);f='('+pr(f)+')' if m==1 else pr(pw(f,N(m)))
 for i in range(m):p=pdiv1(p,a);q=pdiv1(q,a)
 ne=div(prd([ptree(p)]+r),prd([ptree(q)]+s))
 st('On factorise par '+f+' en haut et en bas, puis on simplifie (x != '+pr(a)+') :\n'+lab(e)+' = '+pr(ne))
 return lim(ne,d)
MET.append(mfact)
# --- Valeur absolue ---
def hab(e):
 t=e[0]
 if t=='f':return e[1]=='abs' or hab(e[2])
 if t in('n','x','pi'):return False
 if t=='~':return hab(e[1])
 return hab(e[1]) or hab(e[2])
def rab(e):  # |u| -> u ou -u
 t=e[0]
 if t in('n','x','pi'):return e
 if t=='~':return neg(rab(e[1]))
 if t!='f':return OPS[t](rab(e[1]),rab(e[2]))
 u=rab(e[2])
 if e[1]!='abs':return fn(e[1],u)
 L=ql(u)
 if isi(L):g=gi(L)
 elif L=='B':raise Unk
 elif isz(L[1]):
  g=L[2]
  if g==0:raise Side
  if g==2:raise Unk
 else:g=sg(L[1])
 v=u if g>0 else neg(u)
 G[2].append('|'+pr(u)+'| = '+pr(v)+' car '+pr(u)+(' > 0' if g>0 else ' < 0'))
 return v
def mabs(e,k,d):
 if not hab(e):return None
 del G[2][:]
 n=smq(rab(e))
 st('Près du point :\n'+nts()+'Donc '+lab(e)+' = '+pr(n))
 return lim(n,d)
MET.append(mabs)
