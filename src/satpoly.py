# satpoly.py - SAT Math Solver: algebra engine (part 1)
# - gauss: linear systems with no/one/infinite solutions
# - polyfit: detects if f(x) is a polynomial (deg<=6) by
#   sampling and returns its exact-ish coefficients
# - proots: all polynomial roots (closed form / Durand-Kerner)
# - ratfact: exact rational roots + exact quadratic remainder
# - factstr / pstr / qexact: exact text output
# - aff: detects linear (affine) equations in several vars
import math
from satcore import *


# ---------- linear algebra ----------
def gauss(A, b):
  # Gauss-Jordan with partial pivoting.
  # returns ("one", x) / ("none", None) / ("inf", M,piv)
  n = len(A)
  m = len(A[0])
  M = [A[i][:] + [b[i]] for i in range(n)]
  sc = 1e-300
  for row in M:
    for v in row:
      sc = max(sc, abs(v))
  tol = 1e-10 * sc
  r = 0
  piv = []
  for c in range(m):
    if r >= n:
      break
    p = r
    for i in range(r + 1, n):
      if abs(M[i][c]) > abs(M[p][c]):
        p = i
    if abs(M[p][c]) < tol:
      continue
    M[r], M[p] = M[p], M[r]
    d = M[r][c]
    M[r] = [v / d for v in M[r]]
    for i in range(n):
      if i != r and M[i][c] != 0:
        k = M[i][c]
        M[i] = [M[i][j] - k * M[r][j] for j in range(m + 1)]
    piv.append(c)
    r += 1
  for i in range(r, n):
    if abs(M[i][m]) > tol:
      return ("none", None)
  if r < m:
    return ("inf", (M, piv))
  x = [0.0] * m
  for i in range(r):
    x[piv[i]] = M[i][m]
  return ("one", x)


def snap(v):
  # snap a float to a nearby simple fraction
  f = frac(v, 1000)
  if f:
    return f[0] / f[1]
  if abs(v) < 1e-11:
    return 0.0
  return v


# ---------- polynomial detection ----------
XS = (-3, -2, -1, 0, 1, 2, 3)
TS = (0.37, -1.71, 2.53, 4.9, -5.3, 1.13, 11.3, -12.7)


def polyfit(f, D=6):
  # coefficients highest-first if f is a polynomial of
  # degree <= D, else None. [] means f == 0 everywhere.
  for sh in (0, 0.5, 0.25):
    xs = [x + sh for x in XS[:D + 1]]
    ys = [f(x) for x in xs]
    if None in ys:
      continue
    A = [[x ** j for j in range(D + 1)] for x in xs]
    s = gauss(A, ys)
    if s[0] != "one":
      return None
    mx = max([abs(v) for v in s[1]] + [1e-300])
    c = [0.0 if abs(v) < 1e-9 * mx else snap(v) for v in s[1]]
    ok = 0
    for t in TS:
      y = f(t)
      if y is None:
        continue
      p = 0
      sc = 1
      for j in range(D + 1):
        p += c[j] * t ** j
        sc += abs(c[j] * t ** j)
      if not abs(p - y) <= 1e-9 * sc:  # also rejects nan
        return None
      ok += 1
    if ok < 3:
      continue
    while c and c[-1] == 0:
      c.pop()
    c.reverse()
    return c
  return None


def peval(c, x):
  # Horner, highest-first
  y = 0
  for a in c:
    y = y * x + a
  return y


def coef(a):
  # coefficient as exact string if possible
  e = exact(a)
  return e if e else fmt(a)


def pstr(c, v="x"):
  # polynomial (highest-first) as text
  n = len(c) - 1
  s = ""
  for i in range(len(c)):
    a = c[i]
    if a == 0:
      continue
    k = n - i
    sg = "-" if a < 0 else "+"
    m = coef(abs(a))
    if k > 0 and (" " in m or "√" in m or "π" in m or "/" in m):
      m = "(" + m + ")"
    if k > 0 and m == "1":
      m = ""
    t = m + (v if k > 0 else "") + ("^" + str(k) if k > 1 else "")
    if s:
      s += " " + sg + " " + t
    else:
      s = ("-" if a < 0 else "") + t
  return s or "0"


def proots(c):
  # all roots (complex allowed) of poly c highest-first
  while c and c[0] == 0:
    c = c[1:]
  n = len(c) - 1
  if n < 1:
    return []
  if n == 1:
    return [-c[1] / c[0]]
  if n == 2:
    a, b, cc = c
    D = b * b - 4 * a * cc
    if D >= 0:
      s = math.sqrt(D)
      q = -(b + s) / 2 if b >= 0 else -(b - s) / 2
      if q == 0:
        return [0.0, 0.0]
      return sorted([snap(q / a), snap(cc / q)])
    s = math.sqrt(-D)
    return [complex(-b / (2 * a), -s / (2 * a)),
            complex(-b / (2 * a), s / (2 * a))]
  a = [x / c[0] for x in c]
  R = 1 + max([abs(x) for x in a[1:]])
  z = [R * (0.4 + 0.9j) ** k for k in range(n)]
  for it in range(600):
    mx = 0
    for i in range(n):
      d = 1
      for j in range(n):
        if j != i:
          d *= z[i] - z[j]
      if d == 0:
        d = 1e-12
      dz = peval(a, z[i]) / d
      z[i] -= dz
      mx = max(mx, abs(dz))
    if mx < 1e-15 * R:
      break
  out = []
  for w in z:
    if abs(w.imag) < 1e-7 * max(1, abs(w)):
      w = w.real
      # Newton polish for real roots
      for k in range(5):
        d = peval(dpoly(c), w)
        if d == 0:
          break
        w2 = w - peval(c, w) / d
        if abs(peval(c, w2)) > abs(peval(c, w)):
          break
        w = w2
      s = snap(w)
      if abs(peval(c, s)) <= abs(peval(c, w)) + 1e-12:
        w = s
    out.append(w)
  return out


def dpoly(c):
  n = len(c) - 1
  return [c[i] * (n - i) for i in range(n)]


def realr(z):
  # sorted distinct real roots from a root list
  r = []
  for w in z:
    if not isinstance(w, complex):
      if not [1 for u in r if abs(u - w) < 1e-7 * max(1, abs(w))]:
        r.append(w)
  r.sort()
  return r


def intpoly(c):
  # integer coefficients proportional to c, or None
  ds = []
  for a in c:
    f = frac(a, 10000)
    if not f:
      return None
    ds.append(f)
  L = 1
  for p, q in ds:
    L = L * q // gcd(L, q)
  ic = [p * (L // q) for p, q in ds]
  g = 0
  for v in ic:
    g = gcd(g, v)
  g = g or 1
  return [v // g for v in ic]


def ratfact(c):
  # exact factoring: returns (rational roots [(p,q)], rest)
  # rest = integer poly left after removing rational roots
  ic = intpoly(c)
  if ic is None:
    return None
  rts = []
  while len(ic) > 1:
    if ic[-1] == 0:
      rts.append((0, 1))
      ic = ic[:-1]
      continue
    found = False
    for w in proots([float(v) for v in ic]):
      if isinstance(w, complex):
        if abs(w.imag) > 1e-3 * max(1, abs(w)):
          continue
        w = w.real
      # loose guess, then EXACT integer check below
      f = frac(w, 1000, 1e-5)
      if not f:
        continue
      p, q = f
      n = len(ic) - 1
      if sum([ic[i] * p ** (n - i) * q ** i for i in range(n + 1)]) == 0:
        # divide by (q x - p) exactly (Gauss lemma)
        b = []
        for i in range(n):
          acc = ic[i] + (p * b[-1] if b else 0)
          if acc % q:
            break
          b.append(acc // q)
        if len(b) == n:
          rts.append((p, q))
          ic = b
          found = True
          break
    if not found:
      break
  return rts, ic


def qexact(a, b, c):
  # exact roots of integer quadratic -> list of strings
  D = b * b - 4 * a * c
  den = 2 * a
  if D == 0:
    return [fs(-b, den)]
  k, m = sqf(abs(D))
  if m == 1 and D > 0:
    return [fs(-b - k, den), fs(-b + k, den)]
  g = gcd(gcd(b, k), den)
  b2, k2, d2 = -b // g, k // g, den // g
  if d2 < 0:
    b2, k2, d2 = -b2, k2, -d2
  r = ("" if k2 == 1 else str(k2)) + "√" + str(m)
  if D < 0:
    r = ("" if k2 == 1 else str(k2)) + ("√" + str(m) if m > 1 else "") + "i"
  s = (str(b2) if b2 else "") + "±" + r
  if d2 != 1:
    s = ("(" + s + ")" if b2 else s) + "/" + str(d2)
  return [s]


def fact(p, q, v):
  # factor text for root p/q -> (qx - p)
  if p == 0:
    return v
  t = ("" if q == 1 else str(q)) + v
  return "(" + t + (" - " if p > 0 else " + ") + str(abs(p)) + ")"


def factstr(c, v="x"):
  # factored form of polynomial c (rational roots exact)
  t = ratfact(c)
  if t is None:
    return None
  rts, rest = t
  if not rts:
    return None
  lead = 1
  for p, q in rts:
    lead *= q
  if len(rest) == 1:
    K = c[0] / lead
    rs = ""
  else:
    K = c[0] / (lead * rest[0])
    rs = "(" + pstr(rest, v) + ")"
  rts.sort(key=lambda t: t[0] / t[1])
  # group equal factors
  fs_ = []
  for r in rts:
    for g in fs_:
      if g[0] == r:
        g[1] += 1
        break
    else:
      fs_.append([r, 1])
  s = ""
  for (p, q), k in fs_:
    s += fact(p, q, v) + ("^" + str(k) if k > 1 else "")
  ks = coef(K) if K != 1 else ""
  if ks == "-1":
    ks = "-"
  return ks + s + rs


def polyroots(c):
  # (sorted distinct real roots, complex roots) using exact
  # rational roots first (handles repeated roots well)
  t = ratfact(c)
  rr = []
  cz = []
  rest = c
  if t:
    rr = [p / q for p, q in t[0]]
    rest = t[1]
  for w in proots([float(v) for v in rest]) if len(rest) > 1 else []:
    if isinstance(w, complex):
      cz.append(w)
    else:
      rr.append(w)
  return realr(rr), cz


def aff(r, vs):
  # is r affine (linear) in variables vs?
  # returns ([a1..an], c) with r = a1*v1+..+an*vn + c, or None
  n = len(vs)

  def F(p):
    try:
      y = ev(r, dict(zip(vs, p)))
      return None if y != y or abs(y) > 1e300 else y
    except Exception:
      return None
  z = [0.0] * n
  c = F(z)
  if c is None:
    return None
  a = []
  for i in range(n):
    p = z[:]
    p[i] = 1.0
    y = F(p)
    if y is None:
      return None
    a.append(y - c)
  for t in ((0.37, -1.7, 2.3, 1.1), (2.9, 0.61, -1.3, -2.2),
            (-4.1, 3.3, 0.7, 5.5)):
    p = list(t[:n])
    y = F(p)
    if y is None:
      return None
    e = c
    sc = 1 + abs(y)
    for i in range(n):
      e += a[i] * p[i]
      sc += abs(a[i] * p[i])
    if not abs(e - y) <= 1e-8 * sc:
      return None
  return [snap(x) for x in a], snap(c)


def lhs(s):
  # read "L = R" -> (L, R); a bare expression means "= 0"
  p, o = rel(s)
  if o != ["="]:
    if not o:
      return s, "0"
    raise ValueError("need one '='")
  return p[0], p[1]
