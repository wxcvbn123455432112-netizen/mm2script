# Tests sur ordinateur (CPython 3) - NE PAS copier sur la NumWorks.
# Lancer : python3 tests/test_limites.py
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import importlib
M=[importlib.import_module('lim%d'%i) for i in range(1,12)]
parse=M[1].parse if hasattr(M[1],'parse') else None
for m in M:
  for k in ('parse','solve','S'):
    if hasattr(m,k):globals()[k]=getattr(m,k)
def pt(a):
  return {'+inf':'P','-inf':'M'}.get(a) or parse(a)
C=[('(x^2-4)/(x-2)','2',0,'4'),('(3x^2+2x)/(x^2-1)','+inf',0,'3'),('sin(x)/x','0',0,'1'),
('(x^2+x-2)/(x-1)','1',0,'3'),('1/x','0',0,'pas'),('1/x','0',1,'+∞'),('1/x','0',-1,'-∞'),
('x^3-2x^2','-inf',0,'-∞'),('sqrt(x^2+1)-x','+inf',0,'0'),('sqrt(x^2+x)-x','+inf',0,'1/2'),
('(sqrt(x+2)-2)/(x-2)','2',0,'1/4'),('e^x/x^2','+inf',0,'+∞'),('x*e^x','-inf',0,'0'),
('x*ln(x)','0',0,'0'),('ln(x)/x','+inf',0,'0'),('(1+1/x)^x','+inf',0,'e'),('x-ln(x)','+inf',0,'+∞'),
('(e^x-1)/x','0',0,'1'),('(1-cos(x))/x^2','0',0,'1/2'),('sin(x)/x','+inf',0,'0'),('x+sin(x)','+inf',0,'+∞'),
('sin(x)','+inf',0,'pas'),('ln(x)','0',0,'-∞'),('(2x+1)/(x-3)','-inf',0,'2'),('tan(x)/x','0',0,'1'),
('sin(2x)/sin(3x)','0',0,'2/3'),('ln(x)/(x-1)','1',0,'1'),('x*sin(1/x)','+inf',0,'1'),
('(e^x+x)/(e^x-1)','+inf',0,'1'),('x-x^2/(x+1)','+inf',0,'1'),('ln(x+1)-ln(x)','+inf',0,'0'),
('sqrt(x^2+1)/(x+1)','-inf',0,'-1'),('x*(sqrt(x^2+1)-x)','+inf',0,'1/2'),('x^x','0',0,'1'),
('abs(x)/x','0',0,'pas'),('sqrt(x-1)','0',0,'f non'),('ln(x^2+1)','2',0,'ln(5)'),
('(x^2-4)/(x^2-5x+6)','2',0,'-4'),('x*e^(1/x)','0',1,'non résolue')]
bad=0
for f,a,s,r in C:
  ok,t=solve(parse(f),pt(a),s)
  if not t.startswith(r):bad+=1;print('ECHEC',f,a,s,'->',t,'attendu',r)
print(len(C)-bad,'/',len(C),'tests OK')
