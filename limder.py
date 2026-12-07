# limder.py - Limites & Derivees (Terminale)
# Pour NumWorks (MicroPython). Lancer le script
# puis suivre les menus. Saisie : x + - * / ^
# (ou **), sqrt( ), exp( ) ou e^( ), ( ).
from math import exp,sqrt,sin,cos

# ---------- Affichage pagine ----------
W=30;H=10;_c=[0]
def P(s=""):
  print(s);_c[0]+=1+len(s)//W
  if _c[0]>=H:
    input("  ..[EXE]");_c[0]=0
def pause():
  input("[EXE] pour continuer");_c[0]=0

# ---------- Nombres ----------
def gcd(a,b):
  while b:a,b=b,a%b
  return abs(a)
def nb(v):
  if isinstance(v,float):
    if abs(v)<1e15 and v==int(v):return str(int(v))
    return '%.6g'%v
  return str(v)
def N(v):
  if isinstance(v,float) and abs(v)<1e15 and v==int(v):v=int(v)
  return ('n',v)
X=('x',)
def isc(t):return t[0]=='n' or(t[0]=='/' and t[1][0]=='n' and t[2][0]=='n')
def pq(t):return (t[1],1) if t[0]=='n' else (t[1][1],t[2][1])
def fr(p,q):
  # fraction p/q reduite (ou flottant)
  if q==0:raise ZeroDivisionError
  if type(p)==int and type(q)==int:
    g=gcd(p,q);p//=g;q//=g
    if q<0:p,q=-p,-q
    return N(p) if q==1 else ('/',N(p),N(q))
  return N(p/q)
def hx(t):
  # True si l'expression depend de x
  if t==X:return True
  for k in t[1:]:
    if type(k)==tuple and hx(k):return True
  return False

# ---------- Constructeurs simplifiants ----------
# Noeuds: n x + - * / ^(n entier) s=sqrt e=exp m=oppose S=sin C=cos
def cf(t):
  # separe coefficient constant (p,q) et reste
  if isc(t):return pq(t),None
  if t[0]=='m':
    (p,q),r=cf(t[1]);return (-p,q),r
  if t[0]=='*' and isc(t[1]):return pq(t[1]),t[2]
  return (1,1),t
def ng(t):return cf(t)[0][0]<0 or(t[0]=='/' and ng(t[1]))
def bs(t):return (t[1],t[2]) if t[0]=='^' else (t,1)
def fe(t):
  # isole un facteur e^u : t = r*e^u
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
def sq(u):
  if u[0]=='n' and type(u[1])==int and u[1]>=0:
    r=int(sqrt(u[1])+.5)
    if r*r==u[1]:return N(r)
  return ('s',u)
def neg(a):
  if isc(a):
    p,q=pq(a);return fr(-p,q)
  if a[0]=='m':return a[1]
  if a[0]=='*' and isc(a[1]):return mul(neg(a[1]),a[2])
  if a[0]=='/':return div(neg(a[1]),a[2])
  return ('m',a)
def tm(t,s):
  # liste des termes [coef,reste] d'une somme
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
    # facteur commun e^u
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
  c=fr(p*n,q*m);p,q=pq(c)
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
  if o=='s':return sq(simp(t[1]))
  if o=='e':return ex(simp(t[1]))
  if o in 'SC':return (o,simp(t[1]))
  if o=='^':return pw(simp(t[1]),t[2])
  return {'+':add,'-':sub,'*':mul,'/':div}[o](simp(t[1]),simp(t[2]))

# ---------- Ecriture d'une expression ----------
def pr(t):
  o=t[0]
  if o in '+-':return 1
  if o=='m' or(o=='n' and t[1]<0):return 2
  if o in '*/':return 3
  return 4 if o=='^' else 5
def Pa(t,k):
  s=S(t)
  return '('+s+')' if pr(t)<k else s
def S(t):
  o=t[0]
  if o=='n':return nb(t[1])
  if o=='x':return 'x'
  if o in 'sSC':return {'s':'sqrt','S':'sin','C':'cos'}[o]+'('+S(t[1])+')'
  if o=='e':
    u=t[1]
    return 'e^'+(S(u) if u==X or(u[0]=='n' and u[1]>=0) else '('+S(u)+')')
  if o=='m':return '-'+Pa(t[1],3)
  if o=='^':
    n=t[2];return Pa(t[1],5)+'^'+(str(n) if n>=0 else '('+str(n)+')')
  a,b=t[1],t[2]
  if o in '+-':return S(a)+o+Pa(b,3)
  if o=='/':return Pa(a,2)+'/'+Pa(b,4)
  sa=Pa(a,2)
  if a[0]=='/':sa='('+sa+')'
  sb=Pa(b,3)
  if a[0]=='n' and abs(a[1])!=1 and(sb[0].isalpha() or sb[0]=='('):return sa+sb
  return sa+'*'+sb

# ---------- Evaluation numerique ----------
def ev(t,v):
  o=t[0]
  if o=='n':return t[1]
  if o=='x':return v
  if o=='m':return -ev(t[1],v)
  if o=='^':return ev(t[1],v)**t[2]
  if o in 'seSC':
    return {'s':sqrt,'e':exp,'S':sin,'C':cos}[o](ev(t[1],v))
  a,b=ev(t[1],v),ev(t[2],v)
  if o=='+':return a+b
  if o=='-':return a-b
  if o=='*':return a*b
  return a/b

# ---------- Lecture d'une expression ----------
def tok(s):
  s=s.replace('**','^').replace(' ','').replace('√','sqrt').lower()
  T=[];i=0;L=len(s)
  while i<L:
    c=s[i]
    if c in '0123456789.':
      j=i
      while j<L and s[j] in '0123456789.':j+=1
      try:T.append(int(s[i:j]) if '.' not in s[i:j] else float(s[i:j]))
      except:raise ValueError("nombre invalide")
      i=j;continue
    for w in ('sqrt','exp','sin','cos'):
      if s[i:i+len(w)]==w:
        T.append(w);i+=len(w);break
    else:
      if c not in 'xe+-*/^()':raise ValueError("symbole '"+c+"' ?")
      T.append(c);i+=1
  return T
def parse(s):
  T=tok(s);p=[0]
  if not T:raise ValueError("saisie vide")
  def pk():return T[p[0]] if p[0]<len(T) else None
  def nx():
    t=pk();p[0]+=1;return t
  def E():
    t=Tm()
    while pk() in ('+','-'):
      o=nx();t=(o,t,Tm())
    return t
  def Tm():
    t=U()
    while 1:
      c=pk()
      if c in ('*','/'):
        nx();t=(c,t,U())
      elif c is not None and c not in ('+','-',')','^'):t=('*',t,U())
      else:return t
  def U():
    if pk()=='-':
      nx();return ('m',U())
    if pk()=='+':
      nx();return U()
    return Po()
  def Po():
    b=A()
    if pk()=='^':
      nx();q=U()
      if b==('E',):return ('e',q)
      if hx(q):raise ValueError("exposant avec x : hors programme")
      v=ev(q,0)
      if v!=int(v):raise ValueError("exposant non entier (sqrt ?)")
      return ('^',b,int(v))
    return ('e',N(1)) if b==('E',) else b
  def A():
    c=nx()
    if c is None:raise ValueError("expression incomplete")
    if type(c)!=str:return N(c)
    if c=='x':return X
    if c=='e':return ('E',)
    if c in ('sqrt','exp','sin','cos'):
      if nx()!='(':raise ValueError("'(' attendue apres "+c)
      t=E()
      if nx()!=')':raise ValueError("')' manquante")
      return ({'sqrt':'s','exp':'e','sin':'S','cos':'C'}[c],t)
    if c=='(':
      t=E()
      if nx()!=')':raise ValueError("')' manquante")
      return t
    raise ValueError("'"+c+"' mal place")
  t=E()
  if pk() is not None:raise ValueError("')' en trop ?")
  return t

# ---------- MODULE 2 : derivation pas a pas ----------
def idf(*w):
  for k in range(len(w)):P("uv"[k]+" = "+S(w[k]))
def der(nm,w,lv):
  d,r=D(w,lv+1)
  P(nm+"' = "+S(d)+(" ["+r+"]" if r else ""))
  return d
def fin(t,raw,lv):
  lb="f'(x)" if lv==0 else "Donc ("+S(t)+")'"
  P(lb+" = "+S(raw))
  s=simp(raw)
  if S(s)!=S(raw):P("  = "+S(s))
  return s,""
def D(t,lv):
  # renvoie (derivee, regle) ; affiche les etapes
  if not hx(t):return N(0),"a -> 0"
  o=t[0]
  if t==X:return N(1),"ax -> a"
  if o=='*' and not hx(t[1]) and t[2]==X:return t[1],"ax -> a"
  if o=='^' and t[1]==X:
    n=t[2]
    if n==2:return mul(N(2),X),"x^2 -> 2x"
    return mul(N(n),pw(X,n-1)),"x^n -> nx^(n-1)"
  if o=='/' and not hx(t[1]) and(t[2]==X or(t[2][0]=='^' and t[2][1]==X)):
    k=t[1];n=1 if t[2]==X else t[2][2]
    r="1/x -> -1/x^2" if n==1 else "1/x^n -> -n/x^(n+1)"
    if k!=N(1):r="k*u -> ku' et "+r
    return div(mul(k,N(-n)),pw(X,n+1)),r
  if o=='s' and t[1]==X:return div(N(1),mul(N(2),t)),"sqrt(x) -> 1/(2sqrt(x))"
  if o=='e':
    if t[1]==X:return t,"e^x -> e^x"
    (p,q),r=cf(t[1])
    if r==X:return mul(fr(p,q),t),"e^(kx) -> ke^(kx)"
  if o in 'SC':raise ValueError("sin/cos : hors formulaire")
  if lv:P("> Calcul de ("+S(t)+")'")
  if o in '+-':
    P(("Somme" if o=='+' else "Difference")+" : (u"+o+"v)'=u'"+o+"v'")
    idf(t[1],t[2])
    return fin(t,(o,der('u',t[1],lv),der('v',t[2],lv)),lv)
  if o=='m':
    P("-u = k*u (k=-1) : (ku)'=ku'");idf(t[1])
    return fin(t,('m',der('u',t[1],lv)),lv)
  a,b=t[1],t[2] if len(t)>2 else None
  if o=='*':
    if not hx(b):a,b=b,a
    if not hx(a):
      P("Produit par k : (ku)'=ku'");P("k = "+S(a));idf(b)
      return fin(t,('*',a,der('u',b,lv)),lv)
    P("Produit : (uv)'=u'v+uv'");idf(a,b)
    du=der('u',a,lv);dv=der('v',b,lv)
    return fin(t,('+',('*',du,b),('*',a,dv)),lv)
  if o=='/':
    if not hx(b):
      P("u/k : (u/k)'=u'/k");P("k = "+S(b));idf(a)
      return fin(t,('/',der('u',a,lv),b),lv)
    if not hx(a):
      if a==N(1):P("Inverse : (1/u)'=-u'/u^2")
      else:P("k/u=k*(1/u) : (k/u)'=k*(-u'/u^2)");P("k = "+S(a))
      P("u = "+S(b));du=der('u',b,lv)
      r=('/',('m',du),('^',b,2))
      return fin(t,r if a==N(1) else ('*',a,r),lv)
    P("Quotient : (u/v)'=(u'v-uv')/v^2");idf(a,b)
    du=der('u',a,lv);dv=der('v',b,lv)
    return fin(t,('/',('-',('*',du,b),('*',a,dv)),('^',b,2)),lv)
  if o=='^':
    n=t[2];P("Composee u^n : (u^n)'=nu'u^(n-1)");idf(a);P("n = "+str(n))
    return fin(t,('*',('*',N(n),der('u',a,lv)),('^',a,n-1)),lv)
  if o=='s':
    P("Composee : (sqrt(u))'=u'/(2sqrt(u))");idf(a)
    return fin(t,('/',der('u',a,lv),('*',N(2),t)),lv)
  P("Composee : (e^u)'=u'e^u");idf(a)
  return fin(t,('*',der('u',a,lv),t),lv)
def derivee():
  while 1:
    _c[0]=0
    s=input("f(x) = (vide=retour) ")
    if not s:return
    try:
      f=simp(parse(s));P("On lit : f(x) = "+S(f));P("-"*24)
      d,r=D(f,0)
      if r:P("Formule : "+r)
      P("=> f'(x) = "+S(d))
    except ZeroDivisionError:P("Erreur : division par 0")
    except Exception as e:P("Erreur : "+str(e))
    pause()

# ---------- Saisies securisees ----------
def ask(m,c=None):
  while 1:
    try:
      t=parse(input(m))
      if hx(t):raise ValueError("pas de x ici")
      v=ev(t,0)
      if c and not c(v):raise ValueError("valeur interdite")
      return v
    except Exception as e:print("Erreur :",e)
def aski(m,mn=1):
  return int(ask(m+" (entier>="+str(mn)+") ",lambda v:v==int(v) and v>=mn))
def menu(t,L,z="Retour"):
  print("\n== "+t+" ==")
  for i in range(len(L)):print(str(i+1)+" "+L[i])
  print("0 "+z)
  return int(ask("Choix ? ",lambda v:v==int(v) and 0<=v<=len(L)))

# ---------- MODULE 1 : limites ----------
def verif(f,xs):
  P("Verification numerique :")
  for v in xs:
    try:y=nb(ev(f,v))
    except:y="depassement"
    P(" f("+nb(v)+") = "+y)
def xn(n):return pw(X,n)
def cc():
  c=menu("CROISSANCES COMPAREES",["a*e^x/x^n en +inf","a*x^n*e^x en -inf",
    "a*x^n/e^x en +inf","e^x+a*x^n en +inf"])
  if not c:return
  a=ask("a (non nul) = ",lambda v:v!=0);n=aski("n =");A=N(a);E=('e',X)
  _c[0]=0;xs=xn(n);sx=S(xs);sg="+inf" if a>0 else "-inf"
  t="lim e^x/x = +inf" if n==1 else "lim e^x/x^n = +inf"
  if c==1:
    f=div(mul(A,E),xs);P("f(x) = "+S(f)+" , x->+inf")
    P("lim e^x = +inf , lim "+sx+" = +inf")
    P("=> forme indeterminee inf/inf")
    P("Croissances comparees (cours) :");P(t+" en +inf")
    if a!=1:P("On multiplie par a = "+nb(a)+(" > 0" if a>0 else " < 0"))
    P("Conclusion : lim f(x) = "+sg);verif(f,[5,10,20,50])
  elif c==2:
    f=mul(mul(A,xs),E);P("f(x) = "+S(f)+" , x->-inf")
    P("lim "+sx+" = "+("+inf" if n%2==0 else "-inf")+" , lim e^x = 0")
    P("=> forme indeterminee inf*0")
    P("Croissances comparees (cours) :")
    P(("lim x*e^x" if n==1 else "lim x^n*e^x")+" = 0 en -inf")
    P("donc lim f(x) = "+nb(a)+"*0 = 0");verif(f,[-5,-10,-20,-50])
  elif c==3:
    f=div(mul(A,xs),E);P("f(x) = "+S(f)+" , x->+inf")
    P("=> forme indeterminee inf/inf")
    P(sx+"/e^x = 1/(e^x/"+sx+")");P("Croissances comparees :")
    P(t+" en +inf");P("Par inverse : "+sx+"/e^x -> 0")
    P("donc lim f(x) = "+nb(a)+"*0 = 0");verif(f,[5,10,20,50])
  else:
    f=add(E,mul(A,xs));P("f(x) = "+S(f)+" , x->+inf")
    if a>0:
      P("lim e^x = +inf , lim "+S(mul(A,xs))+" = +inf")
      P("Somme : lim f(x) = +inf (pas de F.I.)")
    else:
      P("lim e^x = +inf , lim "+S(mul(A,xs))+" = -inf")
      P("=> forme indeterminee inf-inf");P("On factorise par "+sx+" :")
      P("f(x) = "+sx+"*(e^x/"+sx+nb(a)+")")
      P("Croissances comparees :");P(t+" en +inf")
      P("donc la parenthese -> +inf");P("et "+sx+" -> +inf")
      P("Produit : lim f(x) = +inf")
    verif(f,[5,10,20,50])
  pause()
def borne():
  # f = g + b*T avec T = sin ou cos (bornee)
  g=menu("TERME PRINCIPAL g(x)",["a*x^m","a*e^x"])
  if not g:return
  a=ask("a (non nul) = ",lambda v:v!=0)
  if g==1:m=aski("m =");gx=mul(N(a),xn(m))
  else:gx=mul(N(a),('e',X))
  b=ask("b (non nul) = ",lambda v:v!=0)
  T=('S',X) if ask("1:sin(x) 2:cos(x) ? ",lambda v:v in(1,2))==1 else ('C',X)
  d=1
  if g==1:d=-1 if ask("1:x->+inf 2:x->-inf ? ",lambda v:v in(1,2))==2 else 1
  return gx,b,T,d,a*(d**m if g==1 else 1)
def compar():
  r=borne()
  if not r:return
  gx,b,T,d,s=r;_c[0]=0;B=nb(abs(b));st=S(T);sg=S(gx)
  f=add(gx,mul(N(b),T));inf="+inf" if d>0 else "-inf"
  P("f(x) = "+S(f)+" , x->"+inf);P("Pour tout x : -1 <= "+st+" <= 1")
  P("donc -"+B+" <= "+S(mul(N(b),T))+" <= "+B)
  if s>0:
    h=sub(gx,N(abs(b)));P("On minore : f(x) >= "+S(h))
    P("lim ("+S(h)+") = +inf");P("Th. de comparaison :")
    P("f(x) >= h(x) et lim h = +inf");P("=> lim f(x) = +inf")
  else:
    h=add(gx,N(abs(b)));P("On majore : f(x) <= "+S(h))
    P("lim ("+S(h)+") = -inf");P("Th. de comparaison :")
    P("f(x) <= h(x) et lim h = -inf");P("=> lim f(x) = -inf")
  verif(f,[d*10,d*100,d*1000]);pause()
def gend():
  P("f(x) = (a*x^n + b*T(x))/(c*x^n)");P("T = sin ou cos , x -> +inf")
  a=ask("a = ");b=ask("b (non nul) = ",lambda v:v!=0)
  c=ask("c (non nul) = ",lambda v:v!=0);n=aski("n =")
  T=('S',X) if ask("1:sin(x) 2:cos(x) ? ",lambda v:v in(1,2))==1 else ('C',X)
  _c[0]=0;xs=xn(n);sx=S(xs);st=S(T)
  f=('/',add(mul(N(a),xs),mul(N(b),T)),mul(N(c),xs))
  L=div(N(a),N(c));kT=S(div(mul(N(b),T),mul(N(c),xs)))
  K=S(div(N(abs(b)),mul(N(abs(c)),xs)))
  P("f(x) = "+S(f));P("Pour x > 0 : "+sx+" > 0" if n>1 else "On prend x > 0")
  if a:P("f(x) = "+S(L)+" + "+kT)
  P("-1 <= "+st+" <= 1 donc :");P("-"+K+" <= "+kT+" <= "+K)
  P("(on divise par "+S(mul(N(abs(c)),xs))+" > 0)")
  P("Encadrement :");P(S(sub(L,div(N(abs(b)),mul(N(abs(c)),xs))))+" <= f(x)")
  P("  <= "+S(add(L,div(N(abs(b)),mul(N(abs(c)),xs)))))
  P("lim "+K+" = 0 en +inf")
  P("donc les 2 bornes -> "+S(L));P("Th. des gendarmes :")
  P("=> lim f(x) = "+S(L));verif(f,[10,100,1000]);pause()
def conj():
  _c[0]=0
  try:f=simp(parse(input("f(x) = ")))
  except Exception as e:
    print("Erreur :",e);return
  c=ask("1:+inf 2:-inf 3:x->a ? ",lambda v:v in(1,2,3))
  if c==3:
    a=ask("a = ");xs=[a-.1,a-.001,a+.001,a+.1]
  else:xs=[(1 if c==1 else -1)*10**k for k in(1,2,3)]
  P("f(x) = "+S(f));verif(f,xs)
  P("(Conjecture, pas une preuve !)");pause()
def limites():
  while 1:
    c=menu("LIMITES",["Croissances comparees","Th. de comparaison",
      "Th. des gendarmes","Conjecture numerique"])
    if not c:return
    try:[cc,compar,gend,conj][c-1]()
    except Exception as e:print("Erreur :",e)

# ---------- Aide & menu principal ----------
def aide():
  _c[0]=0
  for s in("Saisie : x + - * / ^ ( )","Puissance : x^3 ou x**3",
    "Racine : sqrt(x)","Exp : exp(x) ou e^(x)","3x = 3*x (produit implicite)",
    "ATTENTION : e^2x = e^2*x","  ecrire e^(2x)","Ex: (x^2+1)*e^(-x)",
    "    sqrt(2x+1)/(x-1)","Nombres : 2 ; -1.5 ; 1/3"):P(s)
  pause()
def main():
  while 1:
    c=menu("MATHS TERMINALE",["Limites","Derivees","Aide saisie"],"Quitter")
    if c==0:print("Au revoir !");return
    [limites,derivee,aide][c-1]()
main()
