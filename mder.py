# mder.py : MODULE 2 - derivees pas a pas
from malg import *
def idf(*w):
  for k in range(len(w)):P("uv"[k]+" = "+S(w[k]))
def der(nm,w,lv):
  d,r=D(w,lv+1)
  P(nm+"' = "+S(d)+(" ["+r+"]" if r else ""))
  return d
def fin(t,raw,lv):
  # affiche la formule appliquee puis simplifiee
  P(("f'(x)" if lv==0 else "Donc ("+S(t)+")'")+" = "+S(raw))
  s=simp(raw)
  if S(s)!=S(raw):P("  = "+S(s))
  return s,""
def D(t,lv):
  # renvoie (derivee, regle usuelle ou "")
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
    if k!=N(1):r="ku -> ku' et "+r
    return div(mul(k,N(-n)),pw(X,n+1)),r
  if o=='s' and t[1]==X:return div(N(1),mul(N(2),t)),"sqrt(x) -> 1/(2sqrt(x))"
  if o=='e':
    if t[1]==X:return t,"e^x -> e^x"
    (p,q),r=cf(t[1])
    if r==X:return mul(fr(p,q),t),"e^(kx) -> ke^(kx)"
  if lv:P("> Calcul de ("+S(t)+")'")
  if o in '+-':
    P(("Somme" if o=='+' else "Difference")+" : (u"+o+"v)'=u'"+o+"v'")
    idf(t[1],t[2])
    return fin(t,(o,der('u',t[1],lv),der('v',t[2],lv)),lv)
  if o=='m':
    P("-u=k*u (k=-1) : (ku)'=ku'");idf(t[1])
    return fin(t,('m',der('u',t[1],lv)),lv)
  a=t[1];b=t[2] if len(t)>2 else 0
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
      P("u = "+S(b));r=('/',('m',der('u',b,lv)),('^',b,2))
      return fin(t,r if a==N(1) else ('*',a,r),lv)
    P("Quotient : (u/v)'=(u'v-uv')/v^2");idf(a,b)
    du=der('u',a,lv);dv=der('v',b,lv)
    return fin(t,('/',('-',('*',du,b),('*',a,dv)),('^',b,2)),lv)
  if o=='^':
    n=t[2];P("Composee : (u^n)'=nu'u^(n-1)");idf(a);P("n = "+str(n))
    return fin(t,('*',('*',N(n),der('u',a,lv)),('^',a,n-1)),lv)
  if o=='s':
    P("Composee : (sqrt(u))'=u'/(2sqrt(u))");idf(a)
    return fin(t,('/',der('u',a,lv),('*',N(2),t)),lv)
  P("Composee : (e^u)'=u'e^u");idf(a)
  return fin(t,('*',der('u',a,lv),t),lv)
def go():
  while 1:
    PC[0]=0
    s=input("\nf(x) = (vide=retour) ")
    if not s:return
    try:
      f=simp(parse(s));P("On lit : f(x) = "+S(f));P("-"*26)
      d,r=D(f,0)
      if r:P("Formule : "+r)
      P("=> f'(x) = "+S(d))
      a=input("Tangente en a = ? (vide=non) ")
      if a:
        a=ev(parse(a),0);fa=ev(f,a);da=ev(d,a)
        P("f("+nb(a)+") = "+nb(fa)+" ; f'("+nb(a)+") = "+nb(da))
        P("T : y = f'(a)(x-a)+f(a)")
        P("y = "+nb(da)+"x"+("+" if fa-da*a>=0 else "")+nb(fa-da*a))
    except ZeroDivisionError:P("Erreur : division par 0")
    except Exception as e:P("Erreur : "+str(e))
    pause()
