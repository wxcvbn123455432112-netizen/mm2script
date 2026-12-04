# lim2.py - PARTIE 2/12
# Affichage, Lecture d'une expression, Polynomes : listes de coefficients
from lim1 import E,Err,N,ONE,PI,Undef,X,Z,add,div,fn,mul,neg,pw,radd,rinv,rmul,sub
OPS={'+':add,'-':sub,'*':mul,'/':div,'^':pw}
def subst(e,a):  # f(a) exact (Undef sinon)
 t=e[0]
 if t=='x':return a
 if t in('n','pi'):return e
 if t=='~':return neg(subst(e[1],a))
 if t=='f':return fn(e[1],subst(e[2],a))
 return OPS[t](subst(e[1],a),subst(e[2],a))
# --- Affichage ---
XS=['x']  # texte affiche pour x
def pr(e,c=0):
 t=e[0]
 if t=='n':
  s=str(e[1])
  if e[2]!=1:
   s+='/'+str(e[2])
   if c>1:s='('+s+')'
  elif e[1]<0 and c>0:s='('+s+')'
  return s
 if t=='x':return XS[0]
 if t=='pi':return 'π'
 if t=='~':
  s='-'+pr(e[1],2);return '('+s+')' if c>0 else s
 if t=='f':
  f=e[1];u=e[2]
  if e==E:return 'e'
  if f=='abs':return '|'+pr(u)+'|'
  if f=='exp':return 'e^'+pr(u,4)
  if f=='sqrt':return '√'+pr(u,4)
  return f+'('+pr(u)+')'
 a=e[1];b=e[2]
 if t=='^':
  s=pr(a,4)
  if a[0]=='f' and a!=E and a[1]!='abs':s='('+s+')'
  return s+'^'+pr(b,4)
 if t in('+','-'):
  s=pr(a,1)+t+pr(b,2 if t=='-' else 1);p=1
 elif t=='*':
  l=pr(a,2);r=pr(b,2);p=2
  j=(a[0]=='n' and a[2]==1 and r[0] not in'0123456789-') or r[0]=='('
  s=l+('' if j else '×')+r
 else:
  s=pr(a,2)+'/'+pr(b,3);p=2
 return '('+s+')' if p<c else s
# --- Lecture d'une expression ---
NAMES=('sqrt','exp','ln','log','sin','cos','tan','abs','pi','inf','x','e')
FNS=('sqrt','exp','ln','log','sin','cos','tan','abs')
def tok(s):
 for a,b in(('**','^'),('²','^2'),('³','^3'),('√','sqrt'),('π','pi'),('×','*'),(' ','')):
  s=s.replace(a,b)
 s=s.lower();T=[];i=0;n=len(s)
 while i<n:
  c=s[i]
  if c in'0123456789.':
   j=i
   while j<n and s[j] in'0123456789.':j+=1
   w=s[i:j];i=j
   if w.count('.')>1 or w=='.':raise Err('Nombre mal écrit : '+w)
   if '.' in w:
    a,b=w.split('.');T.append(N(int(a or '0')*10**len(b)+int(b or '0'),10**len(b)))
   else:T.append(N(int(w)))
  elif c.isalpha():
   j=i
   while j<n and s[j].isalpha():j+=1
   w=s[i:j];i=j
   while w:  # decoupe ex: "xsin" -> x,sin
    for m in NAMES:
     if w[:len(m)]==m:break
    else:raise Err('Mot inconnu : '+w)
    T.append(m);w=w[len(m):]
  elif c in'+-*/^()':T.append(c);i+=1
  else:raise Err('Caractère inconnu : '+c)
 R=[]  # multiplications implicites
 for t in T:
  if R:
   p=R[-1]
   if (p==')' or p in('x','pi','e') or p[0]=='n') and (t=='(' or t in NAMES or t[0]=='n'):R.append('*')
  R.append(t)
 return R
class Prs:pass  # etat de la lecture
def nx(p):
 return p.t[p.i] if p.i<len(p.t) else None
def eat(p,c):
 if nx(p)!=c:raise Err("'"+c+"' attendu")
 p.i+=1
def pexp(p):
 e=pterm(p)
 while nx(p) in('+','-'):
  o=nx(p);p.i+=1;b=pterm(p)
  e=add(e,b) if o=='+' else sub(e,b)
 return e
def pterm(p):
 e=pun(p)
 while nx(p) in('*','/'):
  o=nx(p);p.i+=1;b=pun(p)
  e=mul(e,b) if o=='*' else div(e,b)
 return e
def pun(p):
 if nx(p)=='-':p.i+=1;return neg(pun(p))
 if nx(p)=='+':p.i+=1;return pun(p)
 b=pat(p)
 if nx(p)=='^':p.i+=1;return pw(b,pun(p))
 return b
def pat(p):
 t=nx(p)
 if t is None:raise Err('Expression incomplète')
 p.i+=1
 if t[0]=='n':return t
 if t=='x':return X
 if t=='pi':return PI
 if t=='e':return E
 if t=='(':
  e=pexp(p);eat(p,')');return e
 if t in FNS:
  if t=='log':t='ln'
  if nx(p)=='(':
   p.i+=1;a=pexp(p);eat(p,')')
  else:a=pat(p)
  return fn(t,a)
 raise Err('Symbole inattendu : '+t)
def parse(s):
 p=Prs();p.t=tok(s);p.i=0
 if not p.t:raise Err('Expression vide')
 try:e=pexp(p)
 except Undef:raise Err('Expression non définie (division par 0 ?)')
 if p.i<len(p.t):raise Err('Symbole en trop : '+p.t[p.i])
 return e
# --- Polynomes : listes de coefficients ---
# (degre croissant)
def trim(p):
 while len(p)>1 and p[-1]==Z:p.pop()
 return p
def padd(a,b):
 if len(a)<len(b):a,b=b,a
 r=list(a)
 for i in range(len(b)):r[i]=radd(r[i],b[i])
 return trim(r)
def pmul(a,b):
 r=[Z]*(len(a)+len(b)-1)
 for i in range(len(a)):
  for j in range(len(b)):r[i+j]=radd(r[i+j],rmul(a[i],b[j]))
 return trim(r)
def psc(p,c):return trim([rmul(k,c) for k in p])
def topoly(e):  # polynome ou None
 t=e[0]
 if t=='n':return [e]
 if t=='x':return [Z,ONE]
 if t=='~':
  a=topoly(e[1]);return a and psc(a,N(-1))
 if t in('+','-','*'):
  a=topoly(e[1])
  if a is None:return None
  b=topoly(e[2])
  if b is None:return None
  if t=='*':return pmul(a,b)
  return padd(a,b if t=='+' else psc(b,N(-1)))
 if t=='/' and e[2][0]=='n':
  a=topoly(e[1]);return a and psc(a,rinv(e[2]))
 if t=='^' and e[2][0]=='n' and e[2][2]==1 and 0<=e[2][1]<20:
  a=topoly(e[1])
  if a is None:return None
  r=[ONE]
  for i in range(e[2][1]):r=pmul(r,a)
  return r
 return None
