# satgen.py - 14. GENERAL EQUATION SOLVER
# Type an equation, inequality, system (separate with ;)
# or expression. The type is detected automatically:
# linear, quadratic, polynomial (deg<=6), exponential,
# logarithmic, radical, absolute value, rational, trig,
# 2-variable lines/circles, literal equations, systems.
import math
import satcore as C
from satcore import P, ask, num, show, fmt, ex, comp, ev, vars_, hasf
from satnum import *

TRIG = ("sin", "cos", "tan", "sec", "csc", "cot")
NM = ("constant", "linear", "quadratic", "cubic", "quartic",
      "quintic", "degree 6")


def kinds(r):
  # names of the equation's features
  st = []
  k = []
  for i in range(len(r)):
    t = r[i]
    if t[0] in "nv":
      st.append(i)
    elif t[0] == "o":
      b = st.pop()
      a = st.pop()
      if t[1] == "^" and vars_(r[b:i]):
        k.append("exponential")
      elif t[1] == "^" and vars_(r[a:b]):
        try:
          if not C.isint(ev(r[b:i])):
            k.append("radical")
        except Exception:
          pass
      if t[1] == "/" and vars_(r[b:i]):
        k.append("rational")
      st.append(a)
    elif t[0] == "f":
      s = [st.pop() for j in range(t[2])]
      st.append(s[-1])
      n = t[1]
      if n in ("sqrt", "cbrt", "root"):
        k.append("radical")
      elif n in ("ln", "log"):
        k.append("logarithmic")
      elif n == "exp":
        k.append("exponential")
      elif n == "abs":
        k.append("absolute value")
      elif n in TRIG:
        k.append("trig")
  out = []
  for x in k:
    if x not in out:
      out.append(x)
  return out


def logex(x, k):
  # exact form of a root of an exponential / log equation
  if frac(x):
    return None
  if k == "exponential":
    for b, nm in ((10, "log"), (math.e, "ln"), (2, "log_2"),
                  (3, "log_3"), (5, "log_5"), (4, "log_4"),
                  (6, "log_6"), (7, "log_7")):
      try:
        y = b ** x
      except Exception:
        continue
      f = frac(y, 1000)
      if f and abs(f[0]) < 10000:
        return nm + "(" + fs(f[0], f[1]) + ")"
  elif x > 0:
    for b, nm in ((math.e, "e"), (10, "10"), (2, "2")):
      f = frac(math.log(x) / math.log(b), 100)
      if f:
        return nm + "^(" + fs(f[0], f[1]) + ")" if f[1] > 1 else nm + "^" + str(f[0])
  return None


def lcd(r, v, f):
  # multiply a rational equation by its denominators
  ds = [f1(e, v) for e, k in conds(r) if k == "ne0"]
  if not ds:
    return None

  def g(x):
    y = f(x)
    if y is None:
      return None
    for d in ds:
      z = d(x)
      if z is None:
        return None
      y *= z
    return y
  return polyfit(g)


def solve1(L, R, v):
  # solve one equation in one variable, with explanation
  r = diff(L, R)
  f = f1(r, v)
  kd = kinds(r)
  lo = hi = None
  if "trig" in kd:
    lo, hi = 0, (360 if C.DEG else 2 * C.PI)
  c, rr, b = rroots(f, lo, hi)
  if c is not None:
    if c and c[0] < 0:
      c = [-x for x in c]
    n = len(c) - 1
    if n < 1:
      if not c:
        P("Identity: true for ALL " + v)
        P("=> infinitely many solutions")
      else:
        P("Simplifies to " + coef(c[0]) + " = 0: false")
        P("=> NO solution")
      return
    P("Type: " + NM[n] + (" (" + ", ".join(kd) + ")" if kd else ""))
    P("Form: " + pstr(c, v) + " = 0")
    if n == 1 and c[0] != 1:
      P(pstr([c[0], 0], v) + " = " + coef(-c[1]))
    elif n == 2:
      a, bb, cc = c
      D = bb * bb - 4 * a * cc
      P("D = b²-4ac = " + coef(D))
      ic = intpoly(c)
      if ic and abs(D) > 1e-12:
        P("Exact: " + v + " = " + ", ".join(qexact(ic[0], ic[1], ic[2])))
      if D < -1e-12:
        z = proots(c)
        P("Complex: " + fmt(z[0]) + ", " + fmt(z[1]))
    else:
      fx = factstr(c, v)
      if fx:
        P("Factored: " + fx)
      t = ratfact(c)
      if t and len(t[1]) == 3:
        P("Exact: " + ", ".join(qexact(t[1][0], t[1][1], t[1][2])))
    # roots that make the original undefined are rejected
    z, cz = polyroots(c)
    bad = [w for w in z if f(w) is None]
    if n > 2 and cz:
      P("%d complex root(s):" % len(cz))
      P("  " + ", ".join([fmt(w) for w in cz[:4]]))
  elif "rational" in kd and lcd(r, v, f):
    c2 = lcd(r, v, f)
    if c2[0] < 0:
      c2 = [-x for x in c2]
    P("Type: rational")
    P("× denominators -> polynomial:")
    P("  " + pstr(c2, v) + " = 0")
    ic = intpoly(c2)
    if len(c2) == 3 and ic:
      P("Exact: " + ", ".join(qexact(ic[0], ic[1], ic[2])))
    z = realr(proots(c2))
    bad = [w for w in z if f(w) is None or abs(f(w)) > 1e-7]
    rr = [w for w in z if w not in bad]
    b = []
  else:
    P("Type: " + (", ".join(kd) if kd else "nonlinear"))
    P("Numeric solve; each root")
    P("checked in original eq.")
    bad = []
    if "radical" in kd:
      # show extraneous roots created by squaring
      try:
        c2 = polyfit(f1(comp("(" + L + ")^2-(" + R + ")^2"), v))
        if c2 and len(c2) > 1:
          for w in realr(proots(c2)):
            y = f(w)
            if y is None or abs(y) > 1e-7:
              bad.append(w)
      except Exception:
        pass
  if bad:
    P("Rejected (extraneous/undef):")
    P("  " + ", ".join([coef(w) for w in bad]))
  if lo is not None:
    P("Search: " + v + " in [0, " + ("360°)" if C.DEG else "2π)"))
  if not rr:
    P("NO real solution" + ("" if c is not None else " found"))
    if c is None:
      P("(searched |" + v + "| < 10^6)")
  for w in rr[:12]:
    s = v + " = " + ex(w)
    if "exponential" in kd or "logarithmic" in kd:
      e = logex(w, "exponential" if "exponential" in kd else "log")
      if e:
        s = v + " = " + e + " ≈ " + fmt(w)
    P(s)
  if len(rr) > 12:
    P("... %d roots total" % len(rr))
  if b and c is None and len(b) < 5:
    P("Undefined/asymptote/edge: " + ", ".join([fmt(x) for x in b[:5]]))
  if lo is not None and rr:
    P("General: add period k*" + ("360°" if C.DEG else "2π"))


def expr(s):
  # an expression without '=': evaluate / expand / factor
  r = comp(s)
  vs = vars_(r)
  if not vs:
    show("Value", ev(r))
    return
  if len(vs) == 1:
    v = vs[0]
    c = polyfit(f1(r, v))
    if c is not None:
      P("Expanded: " + pstr(c, v))
      fx = factstr(c, v) if len(c) > 2 else None
      if fx:
        P("Factored: " + fx)
    else:
      P("Type: " + ", ".join(kinds(r) or ["expression"]))
  V = {}
  P("Evaluate (EXE=skip):")
  for v in vs:
    s = input(v + "=").strip()
    if not s:
      return
    V[v] = C.val(s)
  show("Value", ev(r, V))


def two(L, R, vs):
  # one equation, two variables
  r = diff(L, R)
  t = aff(r, vs)
  x, y = vs
  if t:
    (a, b), c = t
    P("Linear in " + x + "," + y + ": a line")
    if b:
      P(y + " = " + pstr([-a / b, -c / b], x))
      P("slope = " + coef(-a / b) + ", " + y + "-int = " + coef(-c / b))
    if a:
      P(x + "-int = " + coef(-c / a))
    if not b:
      P("vertical: " + x + " = " + coef(-c / a))
  elif vs == ["x", "y"]:
    try:
      cc = __import__("satcirc")
      if cc.ceq(r):
        return
    except ImportError:
      pass
  P("Give one value to solve")
  P("for the other (EXE=skip)")
  s = input(x + "=").strip()
  if s:
    sub(L, R, {x: C.val(s)}, y)
    return
  s = input(y + "=").strip()
  if s:
    sub(L, R, {y: C.val(s)}, x)


def sub(L, R, V, u):
  # substitute known values, solve for u
  r = diff(L, R)

  def f(z):
    V[u] = z
    try:
      return ev(r, V)
    except Exception:
      return None
  c, rr, b = rroots(f)
  if not rr:
    P("No real " + u)
  for w in rr[:10]:
    show(u, w)


def g_solve():
  P("e.g. 2x+5=15 | x^2-5x+6=0")
  P("2^x=8 | |x-1|<3 | x+y=5;x-y=1")
  s = ask("> ")
  if ";" in s:
    sy = __import__("satsys")
    sy.sysolve([e for e in s.split(";") if e.strip()])
    return
  p, o = rel(s)
  if not o:
    expr(s)
    return
  r = diff(p[0], p[1])
  for i in range(1, len(p) - 1):
    r = r + diff(p[i], p[i + 1])
  vs = vars_(r)
  if o != ["="]:
    if "=" in o:
      C.err("mixed = and <")
      return
    if len(vs) != 1:
      if len(vs) == 2 and len(o) == 1:
        tw = __import__("satineq")
        tw.two(p[0], o[0], p[1])
        return
      C.err("1 variable needed")
      return
    v = vs[0]
    seg = None
    rr = []
    for i in range(len(o)):
      sg, q = isolve(p[i], o[i], p[i + 1], v)
      rr += q
      seg = sg if seg is None else isect(seg, sg)
    a, b = ivstr(seg, v)
    if rr:
      P("Boundary: " + ", ".join([coef(x) for x in rr[:8]]))
    P("Solution: " + b)
    P("Interval: " + a)
    return
  L, R = p
  if not vs:
    P("No variable: statement is")
    P("TRUE" if abs(ev(r)) < 1e-9 else "FALSE")
    return
  if len(vs) == 1:
    solve1(L, R, vs[0])
  elif len(vs) == 2:
    two(L, R, vs)
  else:
    P("Vars: " + ",".join(vs))
    u = ask("Solve for: ")
    if u not in vs:
      C.err("unknown variable")
      return
    V = {}
    for v in vs:
      if v != u:
        V[v] = num(v + "=")
    sub(L, R, V, u)


def run():
  while True:
    C.hdr("EQUATION SOLVER")
    P("Empty line = back to menu")
    try:
      g_solve()
      C.done()
    except C.Back:
      return
    except MemoryError:
      print("! Memory full - restart")
      input()
      return
    except Exception as e:
      print("! " + str(e)[:C.W])
      input("-- EXE --")
