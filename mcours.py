# mcours.py : rappels de cours (formulaires)
from mio import menu,P,pause,PC
C=(("Croissances comparees",("En +inf :"," lim e^x/x = +inf"," lim e^x/x^n = +inf",
  "En -inf :"," lim x*e^x = 0"," lim x^n*e^x = 0")),
 ("Th. de comparaison",("Si f(x) >= g(x) pour x grand"," et lim g = +inf"," alors lim f = +inf",
  "Si f(x) <= h(x) et lim h = -inf"," alors lim f = -inf")),
 ("Th. des gendarmes",("Si g(x) <= f(x) <= h(x)"," et lim g = lim h = L"," alors lim f = L")),
 ("Derivees usuelles",("a -> 0","ax -> a","x^2 -> 2x","x^n -> nx^(n-1)","1/x -> -1/x^2",
  "1/x^n -> -n/x^(n+1)","sqrt(x) -> 1/(2sqrt(x))","e^x -> e^x","e^(kx) -> ke^(kx)")),
 ("Operations",("(u+v)' = u'+v'","(ku)' = ku'","(uv)' = u'v+uv'","(1/u)' = -u'/u^2",
  "(u/v)' = (u'v-uv')/v^2")),
 ("Composees",("(sqrt(u))' = u'/(2sqrt(u))","(u^n)' = nu'u^(n-1)","(e^u)' = u'e^u")))
def go():
  while 1:
    c=menu("RAPPELS DE COURS",[t for t,_ in C])
    if not c:return
    PC[0]=0;P("== "+C[c-1][0]+" ==")
    for s in C[c-1][1]:P(s)
    pause()
