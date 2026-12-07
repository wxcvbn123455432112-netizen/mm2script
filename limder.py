# limder.py : menu principal (Terminale)
# Fichiers requis : mio.py malg.py mder.py
#                   mlim.py mcours.py
from mio import menu,P,pause,PC
def aide():
  PC[0]=0
  for s in("Saisie : x + - * / ^ ( )","Puissance : x^3 ou x**3",
    "Racine : sqrt(x)","Exp : exp(x) ou e^(x)","3x = 3*x (produit implicite)",
    "ATTENTION : e^2x = e^2*x","  -> ecrire e^(2x)","Ex : (x^2+1)*e^(-x)",
    "     sqrt(2x+1)/(x-1)","Nombres : 2 ; -1.5 ; 1/3"):P(s)
  pause()
def main():
  while 1:
    c=menu("MATHS TERMINALE",["Limites","Derivees","Rappels de cours",
      "Aide saisie"],"Quitter")
    if c==0:print("Au revoir !");return
    if c==1:
      from mlim import go;go()
    elif c==2:
      from mder import go;go()
    elif c==3:
      from mcours import go;go()
    else:aide()
main()
