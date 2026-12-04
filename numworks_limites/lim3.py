# lim3.py - PARTIE 3/12
# Operations sur les limites
from lim1 import N,ONE,Undef,X,Z,add,div,isz,mul,neg,radd,rinv,rmul,sg,sub
from lim2 import XS,padd,pmul,pr,psc,topoly,trim
def torat(e):  # fraction rationnelle (P,Q) ou None
 p=topoly(e)
 if p:return (p,[ONE])
 t=e[0]
 if t=='~':
  a=torat(e[1]);return a and (psc(a[0],N(-1)),a[1])
 if t in('+','-','*','/'):
  a=torat(e[1])
  if not a:return None
  b=torat(e[2])
  if not b:return None
  if t=='*':return (pmul(a[0],b[0]),pmul(a[1],b[1]))
  if t=='/':
   if b[0]==[Z]:raise Undef
   return (pmul(a[0],b[1]),pmul(a[1],b[0]))
  c=pmul(b[0],a[1])
  if t=='-':c=psc(c,N(-1))
  return (padd(pmul(a[0],b[1]),c),pmul(a[1],b[1]))
 if t=='^' and e[2][0]=='n' and e[2][2]==1 and abs(e[2][1])<20:
  a=torat(e[1])
  if not a:return None
  n=e[2][1];r=([ONE],[ONE])
  for i in range(abs(n)):r=(pmul(r[0],a[0]),pmul(r[1],a[1]))
  return r if n>=0 else (r[1],r[0])
 return None
def peval(p,a):  # P(a) (Horner)
 r=Z
 for c in reversed(p):r=radd(rmul(r,a),c)
 return r
def pdiv1(p,a):  # P=(x-a)Q+R -> Q
 q=[];r=Z
 for c in reversed(p):
  r=radd(rmul(r,a),c);q.append(r)
 q.pop();q.reverse()
 return q or [Z]
def mult(p,a):  # multiplicite de la racine a
 m=0
 while len(p)>1 and isz(peval(p,a)):p=pdiv1(p,a);m+=1
 return m,p
def ptree(p):  # polynome -> expression
 e=Z
 for k in range(len(p)-1,-1,-1):
  c=p[k]
  if c==Z:continue
  m=X if k==1 else ('^',X,N(k))
  if k==0:m=ONE
  if c[1]<0:e=sub(e,mul(neg(c),m))
  else:e=add(e,mul(c,m))
 return e
def xa(a):return sub(X,a)  # (x-a)
def pdm(a,b):  # division : (quotient,reste)
 a=list(a);n=len(b);q=[Z]*max(1,len(a)-n+1)
 while len(a)>=n and a!=[Z]:
  c=rmul(a[-1],rinv(b[-1]));k=len(a)-n;q[k]=c
  for i in range(n):a[i+k]=radd(a[i+k],neg(rmul(c,b[i])))
  a.pop()
  if not a:a=[Z]
  trim(a)
 return trim(q),a
def smq(e):  # simplifie une fraction rationnelle
 r=torat(e)
 if not r:return e
 P,Q=r;a,b=P,Q
 while b!=[Z]:a,b=b,pdm(a,b)[1]
 if len(a)>1:P=pdm(P,a)[0];Q=pdm(Q,a)[0]
 if len(Q)==1:return ptree(psc(P,rinv(Q[0])))
 return div(ptree(P),ptree(Q))
class FI(Exception):pass   # forme indeterminee
class Unk(Exception):pass  # pas de methode
class Side(Exception):pass # voir gauche/droite
class Dom(Exception):pass  # hors domaine
S=[]  # liste des etapes
# G: point, profondeur, notes,
#    expression, budget
G=[None,0,[],None,0]
def st(t):S.append(t)
# Valeur d'une limite :
# ('F',c,s) limite finie c ; s=1 par
# valeurs >c, -1 par valeurs <c,
# 0 inconnu, 2 constante exacte.
# 'P'=+inf 'M'=-inf 'B'=bornee
def F(c,s=0):return ('F',c,s)
def inf(g):return 'P' if g>0 else 'M'
def isi(L):return L in('P','M')
def gi(L):return 1 if L=='P' else -1
def zr(L):return L[0]=='F' and isz(L[1])
def ls(L):
 if L=='P':return '+∞'
 if L=='M':return '-∞'
 if L=='B':return '(aucune)'
 s=pr(L[1])
 if isz(L[1]) and L[2] in(1,-1):
  s+=' (valeurs '+('>' if L[2]>0 else '<')+'0)'
 return s
def nf(r):return r[1]/r[2]
def fmt(v,n=6):return ('%.'+str(n)+'g')%v
def sbs(t):  # t avec x remplace par a
 XS[0]=pr(G[0][1],3)
 try:return pr(t)
 finally:XS[0]='x'
# --- Operations sur les limites ---
def lneg(L):
 if L=='P':return 'M'
 if L=='M':return 'P'
 if L=='B':return L
 s=L[2];return F(neg(L[1]),-s if s in(1,-1) else s)
def lsum(A,B):
 if A=='B' or B=='B':
  o=B if A=='B' else A
  return o if isi(o) else 'B'
 if isi(A) and isi(B):
  if A!=B:raise FI('∞-∞')
  return A
 if isi(A):return A
 if isi(B):return B
 a,b=A[2],B[2]
 s=b if a==2 else a if b==2 or a==b else 0
 return F(add(A[1],B[1]),s)
def ms(c,s,d,t):  # cote d'un produit
 if s==2 and t==2:return 2
 if s==2:c,s,d,t=d,t,c,s
 if t==2:return 2 if isz(d) else s*sg(d)
 if isz(c):return s*t if isz(d) else s*sg(d)
 if isz(d):return t*sg(c)
 return 0
