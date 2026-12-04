# satadv.py - 2. ADVANCED MATH: quadratics, factoring,
# completing the square, polynomial roots/evaluation/
# operations, exponential growth & decay, other equation
# types (via the general solver), transformations, radicals.
import math
import satcore as C
from satcore import P, ask, num, nums, show, fmt, ex, comp, vars_
from satnum import *


def getpoly(p="Poly in x: "):
  # read a polynomial (or polynomial equation) in one variable
  L, R = lhs(ask(p))
  r = diff(L, R)
  vs = vars_(r)
  v = vs[0] if vs else "x"
  if len(vs) > 1:
    raise ValueError("one variable only")
  c = polyfit(f1(r, v))
  if c is None:
    raise ValueError("not a polynomial deg<=6")
  return c, v


def cf1(a):
  # coefficient prefix: 1 -> "", -1 -> "-"
  return "" if a == 1 else "-" if a == -1 else coef(a)


def quad(a, b, c, v="x"):
  # complete quadratic analysis
  P("f = " + pstr([a, b, c], v))
  D = b * b - 4 * a * c
  P("D = b²-4ac = " + coef(D))
  if D > 1e-12:
    P("D>0: 2 real roots")
  elif abs(D) <= 1e-12:
    P("D=0: 1 real (double) root")
  else:
    P("D<0: 2 complex roots, no x-int")
  P(v + " = (-b ± √D)/(2a)")
  ic = intpoly([a, b, c])
  z = proots([a, b, c])
  if ic and abs(D) > 1e-12:
    ex_ = qexact(ic[0], ic[1], ic[2])
    P("Exact: " + v + " = " + ", ".join(ex_))
  for w in realr(z) if D >= -1e-12 else z:
    P("  " + v + " = " + (ex(w) if not isinstance(w, complex) else fmt(w)))
  f = factstr([a, b, c], v)
  if f:
    P("Factored: " + f)
  h = -b / (2 * a)
  k = c - b * b / (4 * a)
  P("Vertex (h,k) = (" + coef(h) + ", " + coef(k) + ")")
  P("  h = -b/(2a)")
  P("Axis: " + v + " = " + coef(h))
  P("Opens " + ("UP, min" if a > 0 else "DOWN, max") + " = " + coef(k))
  P("Range: y " + ("≥ " if a > 0 else "≤ ") + coef(k))
  P("y-int: (0, " + coef(c) + ")")
  P("Vertex form:")
  P(" " + cf1(a) + "(" + v + (" - " if h >= 0 else " + ") + coef(abs(h)) + ")² " +
    ("+ " if k >= 0 else "- ") + coef(abs(k)))
  P("Sum roots -b/a = " + coef(-b / a))
  P("Product c/a = " + coef(c / a))


def d_quad():
  P("e.g. 2x^2-3x-5 or x^2=4x+1")
  c, v = getpoly("Quadratic: ")
  if len(c) != 3:
    C.err("degree is %d, not 2" % (len(c) - 1))
    return
  quad(c[0], c[1], c[2], v)


def d_abc():
  a, b, c = nums("a,b,c=", 3)
  if a == 0:
    C.err("a=0: not quadratic")
    return
  quad(a, b, c)


def d_factor():
  c, v = getpoly("Expr: ")
  P("Expanded: " + pstr(c, v))
  if len(c) < 3:
    P("Degree < 2 - nothing to factor")
    return
  ic = intpoly(c)
  if ic and ic != c:
    P("= " + coef(c[0] / ic[0]) + "(" + pstr(ic, v) + ")")
  f = factstr(c, v)
  if f:
    P("Factored: " + f)
  else:
    P("No rational roots:")
    P("irreducible over rationals")
  if len(c) == 3:
    a, b, cc = c
    if ic and b * b - 4 * a * cc > 0:
      P("Roots: " + ", ".join(qexact(ic[0], ic[1], ic[2])))
    P("Tip: ac method: find m,n with")
    P(" m*n = ac = " + coef(a * cc) + ", m+n = b = " + coef(b))


def d_csq():
  c, v = getpoly("Quadratic: ")
  if len(c) != 3:
    C.err("need degree 2")
    return
  a, b, cc = c
  h = b / (2 * a)
  k = cc - a * h * h
  P("1) " + pstr(c, v))
  if a != 1:
    P("2) Factor a: " + coef(a) + "(" + pstr([1, b / a, 0], v) + ") " +
      ("+ " if cc >= 0 else "- ") + coef(abs(cc)))
  P("3) Half of b/a = " + coef(h) + ", square = " + coef(h * h))
  P("4) Add & subtract " + coef(h * h) + " inside")
  P("5) " + cf1(a) + "(" + v + (" + " if h >= 0 else " - ") +
    coef(abs(h)) + ")² " + ("+ " if k >= 0 else "- ") + coef(abs(k)))
  P("Vertex: (" + coef(-h) + ", " + coef(k) + ")")
  P("Solve =0: (" + v + "+" + coef(h) + ")² = " + coef(-k / a))
  if -k / a >= 0:
    s = math.sqrt(-k / a)
    P(v + " = " + coef(-h) + " ± " + coef(s))
    P(v + " ≈ " + fmt(-h - s) + " , " + fmt(-h + s))
  else:
    P("negative: no real solution")


def d_roots():
  P("Degree <= 6, e.g. x^3-6x^2+11x-6")
  c, v = getpoly()
  n = len(c) - 1
  P("p = " + pstr(c, v))
  P("Degree %d -> %d roots (complex)" % (n, max(n, 0)))
  if n < 1:
    P("constant: no roots")
    return
  if n == 2:
    quad(c[0], c[1], c[2], v)
    return
  f = factstr(c, v)
  if f:
    P("Factored: " + f)
  t = ratfact(c)
  if t and len(t[1]) == 3:
    a, b, cc = t[1]
    P("Quadratic factor roots:")
    P("  " + ", ".join(qexact(a, b, cc)))
  rr, cz = polyroots(c)
  P("Real roots (%d):" % len(rr))
  for w in rr:
    P("  " + v + " = " + ex(w))
  cz = [w for w in cz if w.imag > 0]
  for w in cz:
    P("  " + v + " = " + fmt(w) + " & conj.")


def d_eval():
  c, v = getpoly()
  a = num(v + " = ")
  y = peval(c, a)
  P("p(" + fmt(a) + ") = " + ex(y))
  P("Remainder thm: p(x)÷(x-" + coef(a) + ")")
  P(" has remainder " + coef(y))
  P("(x-" + coef(a) + ") is " + ("" if abs(y) < 1e-9 else "NOT ") + "a factor")


def padd(a, b, s=1):
  n = max(len(a), len(b))
  a = [0] * (n - len(a)) + a
  b = [0] * (n - len(b)) + b
  r = [a[i] + s * b[i] for i in range(n)]
  while len(r) > 1 and r[0] == 0:
    r = r[1:]
  return r


def pmul(a, b):
  r = [0] * (len(a) + len(b) - 1)
  for i in range(len(a)):
    for j in range(len(b)):
      r[i + j] += a[i] * b[j]
  return r


def pdiv(a, b):
  # long division -> (quotient, remainder)
  a = a[:]
  q = []
  while len(a) >= len(b):
    k = a[0] / b[0]
    q.append(snap(k))
    for j in range(len(b)):
      a[j] -= k * b[j]
    a = a[1:]
  a = [snap(x) for x in a]
  while len(a) > 1 and abs(a[0]) < 1e-12:
    a = a[1:]
  return q or [0], a or [0]


def d_ops():
  a, v = getpoly("p(x)= ")
  b, w = getpoly("q(x)= ")
  if not a or not b:
    C.err("zero polynomial")
    return
  P("p+q = " + pstr(padd(a, b), v))
  P("p-q = " + pstr(padd(a, b, -1), v))
  P("p*q = " + pstr(pmul(a, b), v))
  if len(b) > len(a):
    P("p/q: deg q > deg p")
    return
  q, r = pdiv(a, b)
  P("p÷q: quotient " + pstr(q, v))
  P("remainder " + pstr(r, v))
  if any([x != 0 for x in r]):
    P("p/q = " + pstr(q, v) + " + (" + pstr(r, v) + ")/(" + pstr(b, v) + ")")


def d_exp():
  k = C.menu("EXP MODEL", ["y=a(1+r)^t", "y=a(1-r)^t",
                           "Compound int.", "Continuous",
                           "Half-life", "Doubling", "y=a*b^t"])
  if k == 0:
    raise C.Back()
  if k <= 2:
    P("growth factor b = 1" + ("+" if k == 1 else "-") + "r")
  F = (("y=a(1+r/100)^t", [("y", "final"), ("a", "initial"),
                           ("r", "% growth/period"), ("t", "time")]),
       ("y=a(1-r/100)^t", [("y", "final"), ("a", "initial"),
                           ("r", "% decay/period"), ("t", "time")]),
       ("A=P(1+r/(100n))^(nt)", [("A", "amount"), ("P", "principal"),
                                 ("r", "% annual"), ("n", "times/yr"),
                                 ("t", "years")]),
       ("A=Pe^(rt/100)", [("A", "amount"), ("P", "principal"),
                          ("r", "% annual"), ("t", "years")]),
       ("y=a(1/2)^(t/h)", [("y", "final"), ("a", "initial"),
                           ("t", "time"), ("h", "half-life")]),
       ("y=a*2^(t/d)", [("y", "final"), ("a", "initial"),
                        ("t", "time"), ("d", "doubling time")]),
       ("y=a*b^t", [("y", "final"), ("a", "initial"),
                    ("b", "factor (b>1 grow)"), ("t", "time")]))
  C.hdr("Exp model")
  fsolve(F[k - 1][0], F[k - 1][1], 0)
  P("b>1 growth, 0<b<1 decay;")
  P("rate = |b-1|*100%")


def d_other():
  # exponential / radical / rational / absolute value /
  # nonlinear equations -> general solver
  g = __import__("satgen")
  g.g_solve()


def d_trans():
  P("y = a*f(b(x-h)) + k")
  a, b, h, k = nums("a,b,h,k=", 4)
  if a == 0 or b == 0:
    C.err("a,b must be nonzero")
    return
  if h:
    P("Shift " + ("RIGHT " if h > 0 else "LEFT ") + coef(abs(h)))
  if k:
    P("Shift " + ("UP " if k > 0 else "DOWN ") + coef(abs(k)))
  if a < 0:
    P("Reflect over x-axis")
  if abs(a) != 1:
    P("Vert. " + ("stretch" if abs(a) > 1 else "shrink") + " by " + coef(abs(a)))
  if b < 0:
    P("Reflect over y-axis")
  if abs(b) != 1:
    P("Horiz. " + ("shrink" if abs(b) > 1 else "stretch") + " by 1/" + coef(abs(b)))
  P("Point (x,y) -> (x/b+h, a*y+k)")
  try:
    x, y = nums("Point on f (x,y)=", 2)
    P("Image: (" + coef(x / b + h) + ", " + coef(a * y + k) + ")")
  except C.Back:
    pass
  P("f(x)+k: up k | f(x-h): right h")
  P("-f(x): x-axis flip | f(-x): y-axis")


def d_rad():
  P("Simplify ⁿ√(N), e.g. N=72 n=2")
  N = num("N=")
  n = int(num("index n="))
  f = frac(N, 1000)
  v0 = (abs(N) ** (1 / n)) * (-1 if N < 0 else 1)
  if not f or f[0] < 0 and n % 2 == 0 or n < 2:
    C.err("need rational N>=0")
    return
  p, q = f
  sg = -1 if p < 0 else 1
  p = abs(p)
  # √(p/q) = √(p*q^(n-1))/q
  m = p * q ** (n - 1)
  a = 1
  b = m
  d = 2
  while d ** n <= b:
    while b % d ** n == 0:
      b //= d ** n
      a *= d
    d += 1
  g = gcd(a, q)
  a //= g
  q //= g
  s = ("-" if sg < 0 else "") + ("" if a == 1 and b != 1 else str(a))
  if b != 1:
    s += "√" + str(b) if n == 2 else ("*" if a != 1 else "") + "root(%d,%d)" % (b, n)
  if q != 1:
    s += "/" + str(q)
  P("= " + s + " ≈ " + fmt(v0))
  P("Rules: x^(m/n) = ⁿ√(x^m)")
  P("x^-n = 1/x^n, √a√b = √(ab)")


def run():
  C.loop("ADVANCED", ["Quadratic", "Quad a,b,c", "Factor",
                      "Complete sq", "Poly roots", "Poly eval",
                      "Poly ops", "Exp growth", "Exp/rad/abs",
                      "Transform", "Radicals"],
         [d_quad, d_abc, d_factor, d_csq, d_roots, d_eval, d_ops, d_exp,
          d_other, d_trans, d_rad])
