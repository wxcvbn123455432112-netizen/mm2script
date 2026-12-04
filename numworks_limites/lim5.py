# lim5.py - PARTIE 5/12
# suite
from lim1 import N,ONE,X,Z,add,div,fn,isz,mul,neg,pw,rinv,sg
from lim2 import padd,pr,psc,topoly
from lim3 import F,G,Side,inf,ls,mult,pdiv1,peval,ptree,sbs,st,torat,xa
from lim4 import MET,lim,plim,prd
def mtr(D,p,k,q):  # terme -> expression
 n=[];b=[]
 for f,v in((X,p),(None,k),(('f','ln',X),q)):
  if v==Z:continue
  a=n if v[1]>0 else b
  v=N(abs(v[1]),v[2])
  if f is None:a.append(fn('exp',mul(v,X)))
  elif v==N(1,2):a.append(fn('sqrt',f))
  else:a.append(pw(f,v))
 s=0
 if D[0]=='n' and D[1]<0:D=neg(D);s=1
 r=div(mul(D,prd(n)),prd(b))
 return neg(r) if s else r
def msq(u):  # racine d'un polynome en +-inf
 p=topoly(u);P=G[0]
 if not p or P not in('P','M'):return None
 d=len(p)-1;c=p[-1]
 if c[1]<0 or P=='M' and d%2:return None
 h=N(d,2);g=-1 if P=='M' and (d//2)%2 else 1
 i=Z
 for j in range(d,-1,-1):
  if p[j]!=Z:i=add(i,mtr(p[j],N(j-d),Z,Z))
 T=mtr(ONE,h,Z,Z);D=('f','sqrt',i);C=fn('sqrt',c)
 if g<0:T,D,C=neg(T),neg(D),neg(C)
 G[2].append('En '+ls(P)+' : '+pr(('f','sqrt',u))+' = '+pr(mul(T,('f','sqrt',i)))+'\net '+pr(i)+' → '+pr(c))
 return (C,D,h,Z,Z)
CC=' (croissances comparées)'
def lab(e):return 'f(x)' if e is G[3] else pr(e)
def fa(f,p):  # affiche (x-a)*p
 if p==[ONE]:return f
 if len(p)==1:return f+'×'+pr(p[0],2)
 return f+'('+pr(ptree(p))+')'
def ratf(e,P,Q):  # fraction rationnelle, a fini
 a=G[0][1];s=G[0][2];A=pr(a);fx='x' if isz(a) else '('+pr(xa(a))+')'
 n=ptree(P);q=ptree(Q)
 if e[0]=='/' and topoly(e[1]) and topoly(e[2]):n,q=e[1],e[2]
 if not(e[0]=='/' and topoly(e[1]) and topoly(e[2])) and len(Q)>1:
  st('On met au même dénominateur :\n'+lab(e)+' = '+pr(div(n,q)))
 while 1:
  vp=peval(P,a);vq=peval(Q,a)
  if len(Q)==1:
   n=div(n,q);r=div(vp,vq)
   st('On remplace x par '+A+' :\n'+sbs(n)+' = '+pr(r)+'\n(polynôme, donc continu en '+A+')\nlim = '+pr(r))
   return plim(psc(P,rinv(vq)))
  st('On remplace x par '+A+' :\nnumérateur : '+sbs(n)+' = '+pr(vp)+'\ndénominateur : '+sbs(q)+' = '+pr(vq))
  if not isz(vq):
   r=div(vp,vq)
   st('Dénominateur non nul : la fraction est continue en '+A+'.\nlim = '+pr(vp,2)+'/'+pr(vq,3)+' = '+pr(r))
   R=padd(P,psc(Q,neg(r)))
   if R==[Z]:return F(r,2)
   m,g=mult(R,a);k=sg(peval(g,a))*sg(vq)
   return F(r,k if m%2==0 else k*s)
  if not isz(vp):
   m,g=mult(Q,a);k=sg(vp)*sg(peval(g,a))
   f=fx if m==1 else fx+'^'+str(m)
   t='Forme "'+pr(vp)+'/0" : la limite est infinie.\nÉtude du signe :\ndénominateur = '+fa(f,g)
   if m%2==0:t+='\n'+f+' > 0 des deux côtés.'
   elif s==0:
    st(t+'\n'+fx+' change de signe en '+A+'.');raise Side
   else:
    o=' > ' if s>0 else ' < '
    t+='\n'+('' if isz(a) else 'x'+o+A+' donc ')+fx+o+'0';k*=s
   st(t+'\nLe quotient est '+('positif' if k>0 else 'négatif')+', donc\nlim = '+ls(inf(k)))
   return inf(k)
  P1=pdiv1(P,a);Q1=pdiv1(Q,a)
  t='Forme indéterminée "0/0".\n'+A+' annule le numérateur et le dénominateur : on factorise par '+fx+'.'
  if P1!=[ONE]:t+='\n'+pr(n)+' = '+fa(fx,P1)
  if Q1!=[ONE]:t+='\n'+pr(q)+' = '+fa(fx,Q1)
  st(t)
  P,Q=P1,Q1;n=ptree(P);q=ptree(Q)
  st('On simplifie par '+fx+' (x != '+A+') :\n'+lab(e)+' = '+pr(div(n,q)))
def mrat(e,k,d):
 r=torat(e)
 if not r:return None
 P,Q=r
 if G[0][0]=='F':return ratf(e,P,Q)
 if len(Q)>1 and not(e[0]=='/' and topoly(e[1]) and topoly(e[2])):
  n=div(ptree(P),ptree(Q))
  st('On met au même dénominateur :\n'+pr(e)+' = '+pr(n))
  return lim(n,d)
MET.append(mrat)
