# mio.py : lecture, affichage, saisies (module commun)
from math import exp,sqrt,sin,cos
PC=[0]
def P(s=""):
  # affichage pagine (10 lignes)
  print(s);PC[0]+=1+len(s)//30
  if PC[0]>9:
    input("  ..[EXE]");PC[0]=0
def pause():
  input("[EXE] pour continuer");PC[0]=0
def nb(v):
  if type(v)==float:
    if abs(v)<1e15 and v==int(v):return str(int(v))
    return '%.6g'%v
  return str(v)
def N(v):
  if type(v)==float and abs(v)<1e15 and v==int(v):v=int(v)
  return ('n',v)
X=('x',)
def hx(t):
  # vrai si t depend de x
  if t==X:return 1
  for k in t[1:]:
    if type(k)==tuple and hx(k):return 1
  return 0
# Noeuds : n x + - * / ^ s=sqrt e=exp m=oppose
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
  # expression -> texte
  o=t[0]
  if o=='n':return nb(t[1])
  if o=='x':return 'x'
  if o=='s':return 'sqrt('+S(t[1])+')'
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
def ev(t,v):
  # valeur numerique de t en x=v
  o=t[0]
  if o=='n':return t[1]
  if o=='x':return v
  if o=='m':return -ev(t[1],v)
  if o=='s':return sqrt(ev(t[1],v))
  if o=='e':return exp(ev(t[1],v))
  if o=='^':return ev(t[1],v)**t[2]
  a,b=ev(t[1],v),ev(t[2],v)
  if o=='+':return a+b
  if o=='-':return a-b
  if o=='*':return a*b
  return a/b
def parse(s):
  # texte -> arbre (descente recursive)
  s=s.replace('**','^').replace(' ','').lower()
  T=[];i=0;L=len(s);D='0123456789.'
  while i<L:
    c=s[i]
    if c in D:
      j=i
      while j<L and s[j] in D:j+=1
      try:T.append(float(s[i:j]) if '.' in s[i:j] else int(s[i:j]))
      except:raise ValueError("nombre invalide")
      i=j
    elif s[i:i+4]=='sqrt':T.append('s(');i+=4
    elif s[i:i+3]=='exp':T.append('e(');i+=3
    elif c in 'xe+-*/^()':T.append(c);i+=1
    else:raise ValueError("symbole "+c+" ?")
  if not T:raise ValueError("saisie vide")
  p=[0]
  def pk():return T[p[0]] if p[0]<len(T) else None
  def nx():
    p[0]+=1;return T[p[0]-1] if p[0]<=len(T) else None
  def E():
    t=Tm()
    while pk() in('+','-'):
      o=nx();t=(o,t,Tm())
    return t
  def Tm():
    t=U()
    while 1:
      c=pk()
      if c in('*','/'):
        nx();t=(c,t,U())
      elif c!=None and c not in('+','-',')','^'):t=('*',t,U())
      else:return t
  def U():
    if pk()=='-':
      nx();return ('m',U())
    if pk()=='+':nx()
    return Po()
  def Po():
    b=A()
    if pk()=='^':
      nx();q=U()
      if b=='E':return ('e',q)
      if hx(q):raise ValueError("exposant avec x")
      v=ev(q,0)
      if v!=int(v):raise ValueError("exposant non entier")
      return ('^',b,int(v))
    return ('e',N(1)) if b=='E' else b
  def A():
    c=nx()
    if c==None:raise ValueError("expression incomplete")
    if type(c)!=str:return N(c)
    if c=='x':return X
    if c=='e':return 'E'
    if c in('(','s(','e('):
      if c!='(' and nx()!='(':raise ValueError("( attendue")
      t=E()
      if nx()!=')':raise ValueError(") manquante")
      return t if c=='(' else (c[0],t)
    raise ValueError(c+" mal place")
  t=E()
  if pk()!=None:raise ValueError(") en trop ?")
  return t
def ask(m,c=None):
  # saisie d'un nombre (accepte 1/3, sqrt(2)...)
  while 1:
    try:
      t=parse(input(m))
      if hx(t):raise ValueError("pas de x ici")
      v=ev(t,0)
      if c and not c(v):raise ValueError("valeur interdite")
      return v
    except Exception as e:print("Erreur :",e)
def aski(m):
  return int(ask(m+" (entier>=1) ",lambda v:v==int(v) and v>=1))
def menu(t,L,z="Retour"):
  print("\n+"+"-"*26+"+\n| "+t+" "*(25-len(t))+"|\n+"+"-"*26+"+")
  for i in range(len(L)):print(" "+str(i+1)+") "+L[i])
  print(" 0) "+z)
  return int(ask("Choix ? ",lambda v:v==int(v) and 0<=v<=len(L)))
