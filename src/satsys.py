# satsys.py - 4. SYSTEMS OF EQUATIONS
# 2x2 and 3x3 linear (Cramer + elimination), no/infinite
# solution detection, nonlinear 2-variable systems by
# substitution (exact when possible) or multi-start Newton,
# and "find k for no / infinitely many solutions".
import math
import satcore as C
from satcore import P, ask, num, nums, show, fmt, ex, ev, vars_
from satnum import *


def det2(a, b, c, d):
  return a * d - b * c


def det3(m):
  return (m[0][0] * det2(m[1][1], m[1][2], m[2][1], m[2][2]) -
          m[0][1] * det2(m[1][0], m[1][2], m[2][0], m[2][2]) +
          m[0][2] * det2(m[1][0], m[1][1], m[2][0], m[2][1]))


def eqstr(a, b, vs):
  s = ""
  for i in range(len(vs)):
    if a[i]:
      t = pstr([a[i], 0], vs[i])
      s = (s + (" + " + t if a[i] > 0 else " - " + t[1:])) if s else t
  return (s or "0") + " = " + coef(b)


def linear(A, b, vs):
  n = len(vs)
  for i in range(len(A)):
    P("(%d) " % (i + 1) + eqstr(A[i], b[i], vs))
  if len(A) == n == 2:
    D = det2(A[0][0], A[0][1], A[1][0], A[1][1])
    P("D = a1b2 - a2b1 = " + coef(D))
    if D:
      Dx = det2(b[0], A[0][1], b[1], A[1][1])
      Dy = det2(A[0][0], b[0], A[1][0], b[1])
      P("Dx=" + coef(Dx) + "  Dy=" + coef(Dy))
      P(vs[0] + "=Dx/D, " + vs[1] + "=Dy/D (Cramer)")
    else:
      P("D=0: same slope (parallel")
      P(" or same line)")
  elif len(A) == n == 3:
    D = det3(A)
    P("det = " + coef(D))
  s = gauss(A, b)
  if s[0] == "one":
    P("ONE solution:")
    for i in range(n):
      show("  " + vs[i], s[1][i])
  elif s[0] == "none":
    P("NO solution")
    P("(inconsistent / parallel)")
  else:
    P("INFINITELY many solutions")
    M, piv = s[1]
    free = [j for j in range(n) if j not in piv]
    P("Free: " + ",".join([vs[j] for j in free]))
    for i in range(len(piv)):
      e = coef(M[i][n])
      for j in free:
        if M[i][j]:
          e += (" - " if M[i][j] > 0 else " + ") + pstr([abs(M[i][j]), 0], vs[j])
      P("  " + vs[piv[i]] + " = " + e)


def solvefor(r, u, w):
  # if r is linear in u (coef not depending on w) return
  # function w -> u, else None
  def R(uu, ww):
    try:
      return ev(r, {u: uu, w: ww})
    except Exception:
      return None
  k = None
  for ww in (0.3, -1.7, 2.9):
    a = R(0, ww)
    b = R(1, ww)
    c = R(2.7, ww)
    if a is None or b is None or c is None:
      return None
    if abs(a + 2.7 * (b - a) - c) > 1e-8 * (1 + abs(c)):
      return None
    if k is None:
      k = b - a
    elif abs(k - (b - a)) > 1e-9 * (1 + abs(k)):
      return None
  if not k:
    return None

  def g(ww):
    a = R(0, ww)
    return None if a is None else -a / k
  return g


def newton(R, vs):
  # multi-start Newton for 2 equations in 2 unknowns
  def F(p):
    try:
      V = {vs[0]: p[0], vs[1]: p[1]}
      return [ev(R[0], V), ev(R[1], V)]
    except Exception:
      return None
  sols = []
  st = [-9, -4, -1.5, 0.2, 1.3, 3.7, 8.6]
  for x0 in st:
    for y0 in st:
      p = [x0, y0]
      for it in range(40):
        f = F(p)
        if f is None:
          break
        h = 1e-7
        fa = F([p[0] + h, p[1]])
        fb = F([p[0], p[1] + h])
        if fa is None or fb is None:
          break
        a = (fa[0] - f[0]) / h
        b = (fb[0] - f[0]) / h
        c = (fa[1] - f[1]) / h
        d = (fb[1] - f[1]) / h
        D = a * d - b * c
        if D == 0:
          break
        dx = (f[0] * d - b * f[1]) / D
        dy = (a * f[1] - c * f[0]) / D
        p = [p[0] - dx, p[1] - dy]
        if abs(dx) + abs(dy) < 1e-13 * (1 + abs(p[0]) + abs(p[1])):
          break
      f = F(p)
      if f and abs(f[0]) + abs(f[1]) < 1e-8:
        for q in ([snap(p[0]), snap(p[1])],
                  [snap(round(p[0], 6)), snap(round(p[1], 6))]):
          fq = F(q)
          if fq and abs(fq[0]) + abs(fq[1]) <= abs(f[0]) + abs(f[1]) + 1e-9:
            p = q
        if not [1 for s in sols if abs(s[0] - p[0]) + abs(s[1] - p[1]) < 1e-6]:
          sols.append(p)
  sols.sort()
  return sols


def nonlin(R, vs):
  if len(vs) != 2 or len(R) != 2:
    C.err("nonlinear: 2 eq, 2 vars only")
    return
  sols = None
  # try eq1, eq2, then eq1-eq2 (eliminates x^2+y^2 terms)
  for i in (0, 1, 2):
    for j in (1, 0):
      u, w = vs[j], vs[1 - j]
      e = R[i] if i < 2 else R[0] + R[1] + [("o", "-")]
      g = solvefor(e, u, w)
      if g is None:
        continue
      if i < 2:
        P("Solve eq(%d) for %s," % (i + 1, u))
        P("substitute into eq(%d)" % (2 - i))
      else:
        P("Subtract: eq1-eq2 is linear")
        P("solve it for " + u + ", sub into eq1")
      o = R[1 - i] if i < 2 else R[0]

      def h(z):
        uu = g(z)
        if uu is None:
          return None
        try:
          return ev(o, {u: uu, w: z})
        except Exception:
          return None
      c, rr, b = rroots(h)
      if c is not None and len(c) > 1:
        P("-> " + pstr(c, w) + " = 0")
      sols = []
      for z in rr:
        p = {u: g(z), w: z}
        sols.append([p[vs[0]], p[vs[1]]])
      break
    if sols is not None:
      break
  if sols is None:
    P("Newton's method (numeric)")
    sols = newton(R, vs)
  P("%d real solution(s)" % len(sols))
  for s in sols[:10]:
    P("(" + vs[0] + "," + vs[1] + ") = (" + coef(s[0]) + ", " + coef(s[1]) + ")")


def sysolve(eqs):
  E = [lhs(e) for e in eqs]
  R = [diff(L, Rr) for L, Rr in E]
  vs = []
  for r in R:
    for v in vars_(r):
      if v not in vs:
        vs.append(v)
  vs.sort()
  if not vs or len(vs) > 3:
    C.err("1 to 3 variables")
    return
  A = []
  b = []
  for r in R:
    t = aff(r, vs)
    if t is None:
      break
    A.append(t[0])
    b.append(-t[1])
  else:
    P("Linear system")
    linear(A, b, vs)
    return
  P("Nonlinear system")
  nonlin(R, vs)


def s_22():
  P("a1x + b1y = c1")
  a1, b1, c1 = nums("a1,b1,c1=", 3)
  a2, b2, c2 = nums("a2,b2,c2=", 3)
  linear([[a1, b1], [a2, b2]], [c1, c2], ["x", "y"])
  if b1 and b2:
    P("slopes: " + coef(-a1 / b1) + " , " + coef(-a2 / b2))


def s_33():
  P("ax + by + cz = d")
  A = []
  b = []
  for i in range(3):
    a = nums("row %d a,b,c,d=" % (i + 1), 4)
    A.append(a[:3])
    b.append(a[3])
  linear(A, b, ["x", "y", "z"])


def s_text():
  P("Equations separated by ;")
  P("e.g. 2x+3y=12; x-y=1")
  P("or y=x^2-4; y=2x-1")
  sysolve([e for e in ask("> ").split(";") if e.strip()])


def s_k():
  P("Use k for the unknown const.")
  P("e.g. kx+3y=5; 4x+6y=7")
  eqs = [e for e in ask("> ").split(";") if e.strip()]
  if len(eqs) != 2:
    C.err("need 2 equations")
    return
  R = [diff(L, Rr) for L, Rr in [lhs(e) for e in eqs]]
  vs = ["x", "y"]

  def mat(k):
    A = []
    b = []
    for r in R:
      V = {"k": k}

      def F(p):
        V["x"], V["y"] = p
        return ev(r, V)
      c = F([0, 0])
      A.append([F([1, 0]) - c, F([0, 1]) - c])
      b.append(-c)
    return A, b

  def d(k):
    try:
      A, b = mat(k)
      return det2(A[0][0], A[0][1], A[1][0], A[1][1])
    except Exception:
      return None
  P("Lines are parallel/same when")
  P("a1*b2 - a2*b1 = 0")
  c, rr, bb = rroots(d)
  if c is not None and not c:
    P("det = 0 for every k")
  if not rr:
    P("det never 0: always ONE sol.")
    return
  for k in rr:
    A, b = mat(k)
    s = gauss(A, b)
    P("k = " + ex(k) + ": " + ("NO solution" if s[0] == "none" else
                                "INFINITE solutions"))
  P("other k: exactly one solution")


def run():
  C.loop("SYSTEMS", ["2x2 coeffs", "3x3 coeffs", "Type equations",
                     "Nonlinear", "Find k (no/inf)"],
         [s_22, s_33, s_text, s_text, s_k])
