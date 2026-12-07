# mlim.py : MODULE 1 - limites
from mio import *
def gcd(a,b):
  while b:a,b=b,a%b
  return abs(a)
def fq(p,q):
  # p/q en texte (fraction reduite si entiers)
  if type(p)==int and type(q)==int:
    g=gcd(p,q);p//=g;q//=g
    if q<0:p,q=-p,-q
    return str(p) if q==1 else str(p)+"/"+str(q)
  return nb(p/q)
def xs(m,v="x"):return v if m==1 else v+"^"+str(m)
def mo(a,m,v="x"):
  # monome a*v^m en texte
  return ("" if a==1 else "-" if a==-1 else nb(a))+xs(m,v)
def sg(b):return ("+" if b>0 else "-")+("" if abs(b)==1 else nb(abs(b)))
def verif(f,L,v="x"):
  P("Verification numerique :")
  for x in L:
    try:y=nb(f(x))
    except:y="depassement"
    P(" f("+nb(x)+") = "+y if v=="x" else " u("+nb(x)+") = "+y)
def cc():
  c=menu("CROISSANCES COMPAREES",["a*e^x/x^n en +inf","a*x^n*e^x en -inf",
    "a*x^n/e^x en +inf","e^x+a*x^n en +inf"])
  if not c:return
  a=ask("a (non nul) = ",lambda v:v!=0);n=aski("n =")
  PC[0]=0;X=xs(n);A="" if a==1 else "-" if a==-1 else nb(a)
  t="lim e^x/"+X+" = +inf en +inf"
  if c==1:
    P("f(x) = "+A+"e^x/"+X+" , x->+inf")
    P("lim e^x = +inf , lim "+X+" = +inf")
    P("=> forme indeterminee inf/inf")
    P("Croissances comparees (cours) :");P(t)
    if a!=1:P("On multiplie par "+nb(a)+(" > 0" if a>0 else " < 0"))
    P("Conclusion : lim f(x) = "+("+inf" if a>0 else "-inf"))
    verif(lambda x:a*exp(x)/x**n,[5,10,20,50])
  elif c==2:
    P("f(x) = "+mo(a,n)+"*e^x , x->-inf")
    P("lim "+X+" = "+("+inf" if n%2==0 else "-inf")+" , lim e^x = 0")
    P("=> forme indeterminee inf*0")
    P("Croissances comparees (cours) :");P("lim "+X+"*e^x = 0 en -inf")
    P("donc lim f(x) = "+nb(a)+"*0 = 0")
    verif(lambda x:a*x**n*exp(x),[-5,-10,-20,-50])
  elif c==3:
    P("f(x) = "+mo(a,n)+"/e^x , x->+inf")
    P("=> forme indeterminee inf/inf")
    P(X+"/e^x = 1/(e^x/"+X+")");P("Croissances comparees :");P(t)
    P("Par inverse : "+X+"/e^x -> 0");P("donc lim f(x) = "+nb(a)+"*0 = 0")
    verif(lambda x:a*x**n/exp(x),[5,10,20,50])
  else:
    P("f(x) = e^x"+sg(a)+X+" , x->+inf")
    if a>0:
      P("lim e^x = +inf , lim "+mo(a,n)+" = +inf")
      P("Somme : lim f(x) = +inf (pas de F.I.)")
    else:
      P("lim e^x = +inf , lim "+mo(a,n)+" = -inf")
      P("=> forme indeterminee inf-inf");P("On factorise par "+X+" :")
      P("f(x) = "+X+"*(e^x/"+X+nb(a)+")");P("Croissances comparees :");P(t)
      P("donc la parenthese -> +inf");P("et "+X+" -> +inf")
      P("Produit : lim f(x) = +inf")
    verif(lambda x:exp(x)+a*x**n,[5,10,20,50])
  pause()
def borne():
  # choix de la partie bornee : sin, cos ou (-1)^n
  c=ask("1:sin(x) 2:cos(x) 3:(-1)^n (suite) ? ",lambda v:v in(1,2,3))
  if c==3:return "(-1)^n",lambda k:(-1)**int(k),"n"
  return ("sin(x)",sin,"x") if c==1 else ("cos(x)",cos,"x")
def compar():
  P("f = a*x^m + b*T  (T borne)")
  T,F,v=borne();a=ask("a (non nul) = ",lambda v:v!=0);m=aski("m =")
  b=ask("b (non nul) = ",lambda v:v!=0);d=1
  if v=="x":d=-1 if ask("1:x->+inf 2:x->-inf ? ",lambda v:v in(1,2))==2 else 1
  PC[0]=0;B=nb(abs(b));g=mo(a,m,v);s=a*d**m;f="f(x)" if v=="x" else "u(n)"
  P(f+" = "+g+sg(b)+T+" , "+v+"->"+("+inf" if d>0 else "-inf"))
  P("Pour tout "+v+" : -1 <= "+T+" <= 1")
  P("donc -"+B+" <= "+("" if b==1 else "-" if b==-1 else nb(b))+T+" <= "+B)
  if s>0:
    P("On minore : "+f+" >= "+g+"-"+B);P("lim ("+g+"-"+B+") = +inf")
    P("Th. de comparaison :");P(f+" >= h et lim h = +inf")
  else:
    P("On majore : "+f+" <= "+g+"+"+B);P("lim ("+g+"+"+B+") = -inf")
    P("Th. de comparaison :");P(f+" <= h et lim h = -inf")
  P("=> lim "+f+" = "+("+inf" if s>0 else "-inf"))
  verif(lambda x:a*x**m+b*F(x),[d*10,d*101,d*1000],v);pause()
def gend():
  P("f = (a*x^m + b*T)/(c*x^m)");P("T borne , x -> +inf")
  T,F,v=borne();a=ask("a = ");b=ask("b (non nul) = ",lambda v:v!=0)
  c=ask("c (non nul) = ",lambda v:v!=0);m=aski("m =")
  PC[0]=0;X=xs(m,v);f="f(x)" if v=="x" else "u(n)"
  L=fq(a,c);K=fq(abs(b),abs(c))
  if "/" in K:i=K.index("/");K=K[:i]+"/("+K[i+1:]+X+")"
  else:K=K+"/"+X
  bt=("" if b==1 else "-" if b==-1 else nb(b))+T
  P(f+" = ("+(mo(a,m,v) if a else "")+(sg(b) if a else "")+(T if a else bt)+")/"+(X if c==1 else "("+mo(c,m,v)+")"))
  P("Pour "+v+" > 0 : "+X+" > 0")
  if a:P(f+" = "+L+" + "+bt+"/("+mo(c,m,v)+")")
  P("-1 <= "+T+" <= 1 donc :");P("-"+K+" <= "+bt+"/("+mo(c,m,v)+") <= "+K)
  P("Encadrement :");P(L+" - "+K+" <= "+f+" <= "+L+" + "+K)
  P("lim "+K+" = 0 en +inf");P("donc les 2 bornes -> "+L)
  P("Th. des gendarmes :");P("=> lim "+f+" = "+L)
  verif(lambda x:(a*x**m+b*F(x))/(c*x**m),[10,101,1000],v);pause()
def conj():
  PC[0]=0
  try:f=parse(input("f(x) = "))
  except Exception as e:
    print("Erreur :",e);return
  c=ask("1:+inf 2:-inf 3:x->a ? ",lambda v:v in(1,2,3))
  if c==3:
    a=ask("a = ");L=[a-.1,a-.001,a+.001,a+.1]
  else:L=[(1 if c==1 else -1)*10**k for k in(1,2,3)]
  P("f(x) = "+S(f));verif(lambda x:ev(f,x),L)
  P("(Conjecture, pas une preuve !)");pause()
def go():
  while 1:
    c=menu("LIMITES",["Croissances comparees","Th. de comparaison",
      "Th. des gendarmes","Conjecture numerique"])
    if not c:return
    try:[cc,compar,gend,conj][c-1]()
    except Exception as e:print("Erreur :",e)
