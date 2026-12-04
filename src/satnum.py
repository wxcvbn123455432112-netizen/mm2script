# satnum.py - SAT Math Solver: numeric engine (part 2)
# - nsolve: numeric real roots of any f(x) (scan + bisection)
# - rroots: exact polynomial roots or numeric roots
# - conds/crit/domain: domain restrictions from the formula
# - isolve/ivals/ivstr: inequalities -> interval notation
# - fsolve: "formula solver" - find any unknown in a formula
import math
from satcore import *
from satpoly import *


# ---------- numeric solving ----------
def grid(lo, hi):
  # scan points, generated one at a time to save memory
  if lo is not None:
    for i in range(721):
      yield lo + (hi - lo) * i / 720
    return
  x = 1e6
  while x > 10.5:
    yield -x
    x /= 1.025
  for k in range(-200, 201):
    yield k / 20
  x = 10.0
  while x < 1e6:
    x *= 1.025
    yield x


def bis(f, a, b, fa):
  for i in range(70):
    m = (a + b) / 2
    fm = f(m)
    if fm is None:
      return m
    if (fm < 0) == (fa < 0):
      a, fa = m, fm
    else:
      b = m
  return (a + b) / 2


def edge(f, a, b):
  # boundary between undefined (a) and defined (b)
  for i in range(60):
    m = (a + b) / 2
    if f(m) is None:
      a = m
    else:
      b = m
  return b


def tmin(f, a, b):
  # ternary search for min |f| on [a,b]
  for i in range(80):
    m1 = a + (b - a) / 3
    m2 = b - (b - a) / 3
    y1 = f(m1)
    y2 = f(m2)
    if y1 is None or y2 is None:
      return None
    if abs(y1) < abs(y2):
      b = m2
    else:
      a = m1
  return (a + b) / 2


def nsolve(f, lo=None, hi=None):
  # numeric real roots. returns (roots, poles/breaks)
  R = []
  B = []
  xp = yp = None   # point before previous
  a = fa = None    # previous point
  first = True
  for b in grid(lo, hi):
    fb = f(b)
    if first:
      first = False
      a, fa = b, fb
      continue
    if fa is None and fb is None:
      pass
    elif fa is None or fb is None:
      e = edge(f, a, b) if fa is None else edge(f, b, a)
      fe = f(e)
      fv = fa if fa is not None else fb
      if fe is not None and abs(fe) < 1e-6 * (1 + abs(fv)):
        R.append(e)
      elif abs(e) < 1000 and fe is not None and abs(fe) < 1e10:
        B.append(e)
    elif fa == 0:
      if max(abs(yp or 0), abs(fb)) > 1e-100:
        R.append(a)
    elif fa * fb < 0:
      r = bis(f, a, b, fa)
      fr = f(r)
      if fr is not None and abs(fr) < 1e-6 * (1 + abs(fa) + abs(fb)):
        R.append(r)
      else:
        B.append(r)
    elif yp is not None and abs(a) < 1e4:
      # touching root (double root): local min of |f| near 0
      if abs(fa) <= abs(yp) and abs(fa) <= abs(fb) and fa * yp > 0:
        m = tmin(f, xp, b)
        if m is not None:
          fm = f(m)
          s = max(abs(yp), abs(fb))
          if fm is not None and s > 1e-100 and abs(fm) < 1e-9 * min(1, s):
            R.append(m)
    xp, yp = a, fa
    a, fa = b, fb
    if len(R) > 60:
      break
  if fa == 0 and yp:
    R.append(a)
  return clean(f, R), clean(None, B)


def clean(f, R):
  # snap to fractions and remove duplicates
  out = []
  for r in R:
    s = snap(r)
    if f is None:
      r = s
    else:
      fs_, fr = f(s), f(r)
      if fs_ is not None and (fr is None or abs(fs_) <= abs(fr) + 1e-12):
        r = s
    if not [1 for u in out if abs(u - r) < 1e-6 * max(1, abs(r))]:
      out.append(r)
  out.sort()
  return out


def rroots(f, lo=None, hi=None):
  # real roots of f: (poly coeffs or None, roots, breaks)
  c = None if lo is not None else polyfit(f)
  if c is not None:
    if len(c) < 2:
      return c, [], []
    rr = []
    for w in polyroots(c)[0]:
      if f(w) is not None:
        rr.append(w)
    return c, rr, []
  r, b = nsolve(f, lo, hi)
  return None, r[:40], b


# ---------- domain / critical points from expression tree ----------
def conds(r):
  # sub-expressions that limit the domain:
  # [(rpn, kind)] kind: "ne0" (denominator), "ge0" (even root),
  # "gt0" (log argument)
  st = []
  out = []
  for i in range(len(r)):
    k = r[i]
    t = k[0]
    if t in "nv":
      st.append(i)
    elif t == "o":
      bs = st.pop()
      a = st.pop()
      if k[1] == "/":
        out.append((r[bs:i], "ne0"))
      elif k[1] == "^":
        e = r[bs:i]
        if not vars_(e):
          try:
            v = ev(e)
            if v < 0:
              out.append((r[a:bs], "ne0"))
            if not isint(v):
              q = frac(v, 99)
              if not q or q[1] % 2 == 0:
                out.append((r[a:bs], "ge0"))
          except Exception:
            pass
      st.append(a)
    elif t == "f":
      s = [st.pop() for j in range(k[2])]
      s.reverse()
      arg = r[s[0]:(s[1] if k[2] > 1 else i)]
      if k[1] == "sqrt":
        out.append((arg, "ge0"))
      elif k[1] in ("ln", "log"):
        out.append((arg, "gt0"))
      elif k[1] in ("csc", "cot"):
        out.append((arg + [("f", "sin", 1)], "ne0"))
      elif k[1] in ("tan", "sec"):
        out.append((arg + [("f", "cos", 1)], "ne0"))
      st.append(s[0])
  return [x for x in out if vars_(x[0])]


def crit(r, v, lo=None, hi=None):
  # roots of all domain-limiting sub-expressions of r
  pts = []
  for e, kd in conds(r):
    c, rr, b = rroots(f1(e, v), lo, hi)
    pts += rr + b
  return pts


def holds(y, op):
  if y is None:
    return False
  if abs(y) < 1e-9:
    y = 0
  if op == "<":
    return y < 0
  if op == "<=":
    return y <= 0
  if op == ">":
    return y > 0
  if op == ">=":
    return y >= 0
  if op == "ok":
    return True
  return y == 0


def ivals(pred, pts):
  # intervals where pred(x) is true; pts = all critical points
  p = []
  for x in sorted(pts):
    if not [1 for u in p if abs(u - x) < 1e-9 * max(1, abs(x))]:
      p.append(x)
  # test points
  seq = []  # (lo, hi, inc) pieces in order; points have lo==hi
  if not p:
    return [[None, None, 0, 0]] if pred(0.5) or pred(1.37) else []
  ts = [p[0] - max(1, abs(p[0]))]
  for i in range(len(p) - 1):
    ts.append((p[i] + p[i + 1]) / 2)
  ts.append(p[-1] + max(1, abs(p[-1])))
  segs = []
  for i in range(len(p) + 1):
    lo = p[i - 1] if i > 0 else None
    hi = p[i] if i < len(p) else None
    if pred(ts[i]):
      if segs and segs[-1][1] == lo and lo is not None and segs[-1][3]:
        segs[-1][1] = hi
        segs[-1][3] = 0
      else:
        segs.append([lo, hi, 0, 0])
    if i < len(p):
      x = p[i]
      if pred(x):
        if segs and segs[-1][1] == x:
          segs[-1][3] = 1
        else:
          segs.append([x, x, 1, 1])
  # merge "a point then interval" pieces
  out = []
  for s in segs:
    if out and out[-1][1] == s[0] and s[0] is not None and (out[-1][3] or s[2]):
      out[-1][1] = s[1]
      out[-1][3] = s[3]
    else:
      out.append(s)
  return out


def ivstr(segs, v="x"):
  # interval notation and inequality notation
  if not segs:
    return "no solution (∅)", "none"
  a = []
  b = []
  for lo, hi, il, ih in segs:
    if lo is not None and lo == hi:
      a.append("{" + coef(lo) + "}")
      b.append(v + " = " + coef(lo))
      continue
    L = "(-∞" if lo is None else ("[" if il else "(") + coef(lo)
    R = "∞)" if hi is None else coef(hi) + ("]" if ih else ")")
    a.append(L + ", " + R)
    if lo is None and hi is None:
      b.append("all real " + v)
    elif lo is None:
      b.append(v + (" ≤ " if ih else " < ") + coef(hi))
    elif hi is None:
      b.append(v + (" ≥ " if il else " > ") + coef(lo))
    else:
      b.append(coef(lo) + (" ≤ " if il else " < ") + v +
               (" ≤ " if ih else " < ") + coef(hi))
  return " ∪ ".join(a), " or ".join(b)


def isect(A, B):
  # intersection of two interval lists
  out = []
  for a in A:
    for b in B:
      lo, il = a[0], a[2]
      if lo is None or (b[0] is not None and b[0] > lo):
        lo, il = b[0], b[2]
      elif b[0] == lo:
        il = il and b[2]
      hi, ih = a[1], a[3]
      if hi is None or (b[1] is not None and b[1] < hi):
        hi, ih = b[1], b[3]
      elif b[1] == hi:
        ih = ih and b[3]
      if lo is None or hi is None or lo < hi or (lo == hi and il and ih):
        out.append([lo, hi, il, ih])
  return out


def isolve(L, op, R, v):
  # solve L op R in variable v -> (segments, boundary points)
  r = diff(L, R)
  f = f1(r, v)
  c, rr, b = rroots(f)
  pts = rr + b + crit(r, v)
  return ivals(lambda x: holds(f(x), op), pts), rr


def domain(r, v):
  f = f1(r, v)
  return ivals(lambda x: f(x) is not None, crit(r, v))


# ---------- formula solver ----------
def fsolve(eq, desc, pos=1):
  # eq "A=l*w"; desc list of (var, meaning).
  # user types a value for each, "?" for the unknown.
  P("Formula: " + eq)
  P("Type ? for the unknown")
  V = {}
  unk = None
  for v, d in desc:
    while True:
      s = ask(v + " (" + d + ")=")
      if s == "?":
        if unk:
          err("only one ?")
          continue
        unk = v
        break
      try:
        V[v] = val(s)
        break
      except Exception:
        err("invalid")
  if not unk:
    L, R = eq.split("=")
    P("Check: " + L + " = " + fmt(ev(comp(R), V)))
    return
  L, R = eq.split("=")
  r = diff(L, R)

  def f(x):
    V[unk] = x
    try:
      return ev(r, V)
    except Exception:
      return None
  c, rr, b = rroots(f)
  if pos:
    rp = [x for x in rr if x > 0]
    if rp:
      rr = rp
  if not rr:
    P("No real solution for " + unk)
    return
  for x in rr:
    show(unk, x)


