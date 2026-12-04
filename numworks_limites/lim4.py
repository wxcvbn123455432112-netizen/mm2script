# lim4.py - PARTIE 4/12
# Formes indeterminees
from lim1 import N,ONE,Undef,Z,div,fn,isc,isz,mul,neg,pw,sg
from lim2 import padd,pr,topoly
from lim3 import Dom,F,FI,G,S,Side,Unk,gi,inf,isi,lneg,ls,lsum,ms,mult,peval,st,zr
def lmul(A,B):
 if A=='B' or B=='B':
  o=B if A=='B' else A
  if o=='B':return 'B'
  if isi(o):raise Unk
  if isz(o[1]):return F(Z,0)
  return 'B'
 if isi(A) or isi(B):
  if isi(A) and isi(B):return inf(gi(A)*gi(B))
  i,o=(A,B) if isi(A) else (B,A)
  if isz(o[1]):raise FI('0×∞')
  return inf(gi(i)*sg(o[1]))
 return F(mul(A[1],B[1]),ms(A[1],A[2],B[1],B[2]))
def linv(A):
 if isi(A):return F(Z,gi(A))
 if A=='B':raise Unk
 c,s=A[1],A[2]
 if isz(c):
  if s in(1,-1):return inf(s)
  if s==2:raise Dom
  raise Side
 return F(div(ONE,c),-s if s in(1,-1) else s)
def ldiv(A,B):
 if isi(A) and isi(B):raise FI('∞/∞')
 if zr(A) and zr(B):raise FI('0/0')
 if A=='B' and isi(B):return F(Z,0)
 return lmul(A,linv(B))
def lfn(f,A):  # composee f(u)
 if A=='B':
  if f in('sin','cos','exp','abs'):return 'B'
  raise Unk
 if isi(A):
  if f in('sin','cos'):return 'B'
  if f=='exp':return 'P' if A=='P' else F(Z,1)
  if f=='abs':return 'P'
  if f=='tan':raise Unk
  if A=='M':raise Dom
  return 'P'
 c,s=A[1],A[2]
 if f in('ln','sqrt'):
  g=0 if isz(c) else sg(c)
  if g<0 or g==0 and s==-1:raise Dom
  if g==0:return 'M' if f=='ln' else F(Z,1)
  return F(fn(f,c),s)
 if f=='exp':return F(fn(f,c),s)
 if f=='abs':
  if isz(c):return F(Z,2 if s==2 else 1)
  return F(fn(f,c),s if s in(0,2) else s*sg(c))
 if f=='sin':return F(fn(f,c),s if s==2 or isz(c) else 0)
 if f=='cos':
  if isz(c):return F(ONE,2 if s==2 else -1)
  return F(fn(f,c),2 if s==2 else 0)
 try:v=fn('tan',c)
 except Undef:  # tan en pi/2 + k.pi
  if s in(1,-1):return inf(-s)
  raise Side
 return F(v,s)
def lpow(A,n):  # u^n, n rationnel
 if n[2]==1:
  k=n[1]
  if k<0:return linv(lpow(A,N(-k)))
  if A in('B','P'):return A
  if A=='M':return 'M' if k%2 else 'P'
  c,s=A[1],A[2];v=pw(c,n)
  if s==2:return F(v,2)
  if isz(c):return F(Z,s if k%2 else 1)
  return F(v,s if k%2 or sg(c)>0 else -s)
 if A=='P':return 'P' if n[1]>0 else F(Z,1)
 if A in('M','B'):raise Dom
 c,s=A[1],A[2]
 g=0 if isz(c) else sg(c)
 if g<0 or g==0 and s==-1:raise Dom
 if g==0:return F(Z,1) if n[1]>0 else 'P'
 return F(pw(c,n),s if n[1]>0 else -s)
def plim(p):  # polynome en a fini
 a=G[0][1];s=G[0][2];v=peval(p,a)
 q=padd(p,[neg(v)])
 if q==[Z]:return F(v,2)
 m,g=mult(q,a);k=sg(peval(g,a))
 return F(v,k if m%2==0 else k*s)
RS={'+':'somme','-':'somme','*':'produit','/':'quotient','f':'composée','^':'puissance'}
def fac(e):return fac(e[1])+fac(e[2]) if e[0]=='*' else [e]
def prd(l):
 r=ONE
 for f in l:r=mul(r,f)
 return r
def lim(e,d=0):  # limite de e
 if isc(e):return F(e,2)
 t=e[0];P=G[0]
 if t=='x':return P
 if P[0]=='F':
  p=topoly(e)
  if p:return plim(p)
 A=B=None
 try:
  if t=='f':L=lfn(e[1],lim(e[2],d+1))
  elif t=='^':
   if e[2][0]!='n':  # u^v = e^(v.ln u)
    try:n=fn('exp',mul(e[2],fn('ln',e[1])))
    except Undef:raise Dom
    st('On écrit '+pr(e)+' = '+pr(n))
    return lim(n,d)
   L=lpow(lim(e[1],d+1),e[2])
  elif t=='~':return lneg(lim(e[1],d))
  else:
   A=lim(e[1],d+1);B=lim(e[2],d+1)
   if t=='+':L=lsum(A,B)
   elif t=='-':L=lsum(A,lneg(B))
   elif t=='*':L=lmul(A,B)
   else:L=ldiv(A,B)
 except FI as f:
  return res(e,f.args[0],d)
 if 'B' in(A,B) and L!='B':
  b=e[1] if A=='B' else e[2]
  st(pr(b)+' est bornée (entre -1 et 1 au plus).\n'+('Théorème des gendarmes' if L[0]=='F' else 'Théorème de comparaison')+' :\nlim '+pr(e,2)+' = '+ls(L))
 elif L=='B':
  if d<=1:st(pr(e,2)+' est bornée et oscille : pas de limite.')
 elif d<=1:st('lim '+pr(e,2)+' = '+ls(L)+' ('+RS[t]+')')
 return L
def ql(e):  # limite sans etapes
 n=len(S)
 try:return lim(e,9)
 finally:del S[n:]
# --- Formes indeterminees ---
def res(e,k,d):
 G[1]+=1;G[4]+=1
 try:
  if G[1]>7 or G[4]>40:raise Unk
  st('Forme indéterminée "'+k+'" :\n'+pr(e))
  for m in MET:
   n=len(S)
   try:
    r=m(e,k,d)
    if r:
     t='lim '+pr(e,2)+' = '+ls(r)
     if not S[-1].endswith(ls(r)):st('Donc '+t)
     return r
   except Side:raise
   except Exception:pass
   del S[n:]
  raise Unk
 finally:G[1]-=1
MET=[]  # methodes (ordre d'essai)
