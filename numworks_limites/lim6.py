# lim6.py - PARTIE 6/12
# Programme principal de calcul
from lim1 import X,ev,isc
from lim2 import pr,subst
from lim3 import Dom,F,G,S,Side,Unk,fmt,gi,ls,nf,sbs,st,torat,xa
from lim4 import lim
from lim5 import ratf
# --- Programme principal de calcul ---
def defd(e,x):
 try:
  v=ev(e,x);return v==v
 except OverflowError:return True
 except Exception:return False
def fin(e,a):  # a fini, cote G[0][2]
 try:v=subst(e,a)
 except Exception:v=None
 if v is not None:
  st('On remplace x par '+pr(a)+' :\nf('+pr(a)+') = '+sbs(e)+' = '+pr(v)+'\nf est définie et continue en '+pr(a)+' (fonctions usuelles), donc lim = f('+pr(a)+').')
  return F(v,0)
 r=torat(e)
 if r:return ratf(e,r[0],r[1])
 st('On remplace x par '+pr(a)+' :\n'+sbs(e)+' n\'est pas défini.\nOn étudie chaque partie.')
 return lim(e)
def eqL(A,B):
 if A[0]=='F' and B[0]=='F':return abs(ev(A[1])-ev(B[1]))<1e-9
 return A==B
def core(e,a,s):
 if a in('P','M'):
  G[0]=a
  if e==X or isc(e):st('lim = '+ls(lim(e)))
  return lim(e)
 v=nf(a);h=(1e-3,1e-5,1e-7)
 l=r=True
 for t in h:
  l=l and defd(e,v-t);r=r and defd(e,v+t)
 if not(l or r):raise Dom
 if s==0 and l!=r:
  s=1 if r else -1
  st('f est définie seulement '+('à droite' if r else 'à gauche')+' de '+pr(a)+' :\non cherche la limite '+('à droite (x > ' if r else 'à gauche (x < ')+pr(a)+').')
 if s>0 and not r or s<0 and not l:raise Dom
 G[0]=('F',a,s);n=len(S)
 try:return fin(e,a)
 except Side:
  if s:raise Unk
 del S[n:]
 st('Le calcul dépend du signe de '+pr(xa(a))+' : on étudie la limite à gauche puis à droite de '+pr(a)+'.')
 R=[]
 for t in(-1,1):
  st('*** Limite à '+('gauche (x < ' if t<0 else 'droite (x > ')+pr(a)+') ***')
  G[0]=('F',a,t);R.append(fin(e,a))
 G[0]=('F',a,0)
 if eqL(R[0],R[1]):
  st('Les limites à gauche et à droite sont égales.');return R[1]
 st('Limite à gauche : '+ls(R[0])+'\nLimite à droite : '+ls(R[1])+'\nElles sont différentes : f n\'a pas de limite en '+pr(a)+'.')
 return ('N',R[0],R[1])
def rtxt(L):  # texte du resultat
 if L[0]=='N':return "pas de limite (gauche : "+rtxt(L[1])+", droite : "+rtxt(L[2])+")"
 if L[0]!='F':return ls(L)
 c=L[1];t=pr(c)
 if c[0]!='n':t+=' ≈ '+fmt(ev(c))
 return t
def chk(e,a,s):  # controle numerique
 if a in('P','M'):X0=[gi(a)*10**k for k in(2,3,5,7)]
 elif s==0:v=nf(a);X0=(v-1e-4,v+1e-4)
 else:X0=[nf(a)+s*10**-k for k in(3,5,7)]
 R=[]
 for x in X0:
  try:R.append('\nf('+fmt(x,10)+') ≈ '+fmt(ev(e,x)))
  except Exception:pass
 return 'Contrôle numérique (indicatif) :'+''.join(R[-2:])
def solve(e,a,s):
 # renvoie (ok, texte resultat)
 del S[:];G[1]=0;G[3]=e;G[4]=0;del G[2][:]
 try:
  L=core(e,a,s)
  if L=='B':
   if e[0]=='f' and e[1] in('sin','cos'):
    st(pr(e)+' oscille entre -1 et 1 sans se stabiliser : pas de limite.');return 1,'pas de limite'
   raise Unk
  t=rtxt(L)
  st('Conclusion :\nlim = '+t)
  st(chk(e,a,G[0][2] if G[0][0]=='F' else 0))
  return 1,t
 except Dom:
  st("f n'est pas définie au voisinage du point (ou d'un côté) : limite impossible.")
  return 0,'f non définie près du point'
 except MemoryError:
  del S[:];st('Mémoire insuffisante : expression trop complexe.')
 except Exception:
  st("Je ne sais pas résoudre cette limite avec mes méthodes. Je préfère ne pas inventer de résultat.")
 return 0,'non résolue'
