# lim8.py - PARTIE 8/12
# Quantite conjuguee
from lim1 import N,ONE,Z,add,div,isc,mul,pw,sg
from lim2 import pr
from lim3 import G,Unk,ls,st
from lim4 import MET
from lim5 import CC,lab,mtr
from lim7 import dpt,key,mdv,mlim,mono,msum,rsub
def cc(m):  # croissances comparees ?
 K=[v for v in key(m) if v]
 return K and min(K)<0<max(K)
def dom(L):  # terme preponderant
 L=sorted(L,key=key,reverse=True);K=[key(m) for m in L];x=max(K);c=Z;T=None;w=''
 for i in range(len(L)):
  if K[i]==x:
   c=add(c,L[i][0])
   if T is None:T=(ONE,ONE)+L[i][2:]
 if sg(c)==0:raise Unk
 i=Z
 for m in L:
  r=mdv(m,T)
  if key(m)!=x and cc(r):w=CC
  i=add(i,mtr(r[1],r[2],r[3],r[4]))
 return T,c,i,w
def nts():
 t='\n'.join(G[2]);del G[2][:]
 return t+'\n' if t else ''
def fx2(T,i):
 t=mtr(ONE,T[2],T[3],T[4])
 return pr(mul(t,i)) if t!=ONE else pr(i)
def mdom(e,k,d):
 if not dpt():return None
 del G[2][:]
 m=mono(e)
 if m:
  L=mlim(m)
  st(nts()+'lim '+pr(e,2)+' = '+ls(L)+(CC if cc(m) else ''))
  return L
 if e[0]=='/':
  a=msum(e[1]);b=a and msum(e[2])
  if not b:return None
  Ta,ca,ia,w1=dom(a);Tb,cb,ib,w2=dom(b)
  R=(div(ca,cb),ONE,rsub(Ta[2],Tb[2]),rsub(Ta[3],Tb[3]),rsub(Ta[4],Tb[4]))
  L=mlim(R);r=mtr(ONE,R[2],R[3],R[4])
  t=nts()+'On factorise par les termes prépondérants :'
  for u,T,i in((e[1],Ta,ia),(e[2],Tb,ib)):
   if pr(u)!=fx2(T,i):t+='\n'+pr(u)+' = '+fx2(T,i)
  st(t)
  t='Donc '+lab(e)+' = '+pr(mul(r,div(ia,ib)))
  for i,c in((ia,ca),(ib,cb)):
   if not isc(i):t+='\nlim '+pr(i,2)+' = '+pr(c)
  if w1 or w2:t+='\n(les autres termes → 0'+CC+')'
  if r!=ONE:
   t+='\nlim '+pr(r,2)+' = '+ls(mlim((ONE,)+R[1:]))+(CC if cc(R) else '')
  st(t+'\nPar produit, lim = '+ls(L) if r!=ONE else t+'\nPar quotient, lim = '+ls(L))
  return L
 a=msum(e)
 if not a or len(a)<2:return None
 T,c,i,w=dom(a)
 L=mlim((c,)+T[1:]);t=mtr(ONE,T[2],T[3],T[4])
 st(nts()+'On factorise par le terme prépondérant '+pr(t)+' :\n'+lab(e)+' = '+fx2(T,i))
 st('lim '+pr(i,2)+' = '+pr(c)+'\n(les autres termes → 0'+w+')\nlim '+pr(t,2)+' = '+ls(mlim(T))+'\nPar produit, lim = '+ls(L))
 return L
MET.append(mdom)
# --- Quantite conjuguee ---
def hsq(t):
 if t[0]=='~':t=t[1]
 if t[0]=='*' and isc(t[1]):t=t[2]
 return t[0]=='f' and t[1]=='sqrt'
def sq2(t):  # t au carre
 if t[0]=='~':t=t[1]
 c=ONE
 if t[0]=='*' and isc(t[1]):c=pw(t[1],N(2));t=t[2]
 if t[0]=='f' and t[1]=='sqrt':return mul(c,t[2])
 return mul(c,pw(t,N(2)))
