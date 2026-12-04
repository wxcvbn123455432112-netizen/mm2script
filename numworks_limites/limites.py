# limites.py - PARTIE 12/12 : menu
# C'est CE script qu'on lance.
# Il utilise lim1.py ... lim11.py
# (importes dans l'ordre pour
# economiser la memoire).
from gc import collect
for i in range(1,12):
 collect();__import__('lim%d'%i)
collect()
from lim1 import Err
from lim2 import pr,parse
from lim3 import S
from lim6 import solve

W=29   # caracteres par ligne
ASC=0  # mettre 1 si des symboles
# s'affichent mal (→ ∞ √ ≈ × π)
def out(t):  # affiche avec retour a la ligne
 if ASC:
  for a,b in(('→','->'),('∞','inf'),('√','sqrt'),('≈','~'),('×','*'),('π','pi')):t=t.replace(a,b)
 for l in t.split('\n'):
  while len(l)>W:
   i=l.rfind(' ',0,W+1)
   if i<=0:i=W
   print(l[:i]);l=l[i:].lstrip()
  print(l)

def ppt(t):  # lit le point a
 u=t.lower().replace(' ','').replace('∞','inf')
 if u in('inf','+inf'):return 'P'
 if u=='-inf':return 'M'
 e=parse(t)
 if e[0]!='n':raise Err('Point : un nombre (2, -1/3, 0.5) ou +inf, -inf')
 return e
def ask(q,f):  # saisie avec controle
 while 1:
  t=input(q).strip()
  if not t:return None
  try:return (t,f(t))
  except Err as x:out('Erreur : '+str(x))
  except Exception:out('Erreur de saisie.')
def askp():  # point et cote
 a=ask('x tend vers : ',ppt)
 if not a:return None
 a=a[1];s=0
 if a[0]=='n':
  out('Côté ? [EXE]=les deux\n1=droite (x>a) 2=gauche (x<a)')
  c=input('> ').strip()
  s=1 if c=='1' else -1 if c=='2' else 0
 return a,s

L=[]  # derniere limite : f, point, cote, etapes, resultat
def hd():  # en-tete
 a,s=L[1],L[2]
 if a=='P':p='+∞'
 elif a=='M':p='-∞'
 else:p=pr(a)+('' if s==0 else ' (x>'+pr(a)+')' if s>0 else ' (x<'+pr(a)+')')
 return 'lim (x → '+p+') de\nf(x) = '+pr(L[0])
def calc(e,a,s):
 out('Calcul en cours...')
 collect();ok,r=solve(e,a,s)
 L[:]=[e,a,s,list(S),r];del S[:]
 out('\n'+hd()+'\n= '+r)
 if input('Voir les étapes ? [EXE]=oui n=non ').strip().lower()!='n':steps()
def steps():  # affichage progressif
 if not L:return out('Aucune limite calculée.')
 out('\n'+hd());T=L[3];n=len(T)
 for i in range(n):
  out('--- Étape '+str(i+1)+'/'+str(n)+' ---\n'+T[i])
  if i<n-1 and input('[EXE] suite, q=stop ').strip().lower()=='q':return
 out('*** Résultat : '+L[4]+' ***');input('[EXE] menu ')

EX=('(x^2-4)/(x-2)','2','(3x^2+2x)/(x^2-1)','+inf','sin(x)/x','0','(x^2+x-2)/(x-1)','1','1/(x-1)','1','√(x^2+1)-x','+inf','(√(x+2)-2)/(x-2)','2','e^x/x^2','+inf','x*ln(x)','0','(1+1/x)^x','+inf','(1-cos(x))/x^2','0')
AIDE="""Écrire f(x) avec :
+ - * / ^ ( )  ex: 2x, 3(x+1)
x^2 √(x) ou sqrt(x)
e^x ou exp(x)  ln(x)
sin cos tan  abs(x)  pi
Point : 2, -1/3, 0.5, +inf, -inf
Menu 3 : même f, autre point."""

def menu():
 while 1:
  out('\n== LIMITES PAS À PAS ==\n1 Calculer une limite\n2 Voir les étapes\n3 Nouvelle limite (même f)\n4 Exemples\n5 Aide\n0 Quitter')
  c=input('Choix : ').strip()
  try:
   if c=='1':
    f=ask('f(x) = ',parse)
    p=f and askp()
    if p:calc(f[1],p[0],p[1])
   elif c=='2':steps()
   elif c=='3':
    if not L:out('Aucune fonction : choisir 1.')
    else:
     out('f(x) = '+pr(L[0]));p=askp()
     if p:calc(L[0],p[0],p[1])
   elif c=='4':
    for i in range(0,len(EX),2):out(str(i//2+1)+') '+EX[i]+'  x→'+EX[i+1])
    k=input('Numéro : ').strip()
    if k.isdigit() and 0<int(k)<=len(EX)//2:
     k=2*int(k)-2;calc(parse(EX[k]),ppt(EX[k+1]),0)
   elif c=='5':out(AIDE);input('[EXE] menu ')
   elif c=='0':return out('Au revoir !')
  except Exception as x:
   out('Erreur : '+str(x))

menu()
