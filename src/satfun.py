# satfun.py - 3. FUNCTIONS
# define f,g,h; evaluate f(a); tables; zeros; solve f(x)=k;
# inverses; compositions; average rate of change; domain &
# range; analysis of linear/quadratic/exponential functions;
# find a function from points.
import math
import satcore as C
from satcore import P, ask, num, nums, show, fmt, ex, comp, ev, vars_, UF
from satnum import *


def define(s=None):
  # "f(x)=2x^2+3x-5" or just "2x^2+3x-5"
  if s is None:
    P("e.g. f(x)=2x^2+3x-5")
    P("(may use other defined fns)")
    s = ask("> ")
  s = C.norm(s)
  n = "f"
  v = "x"
  if "=" in s:
    h, s = s.split("=", 1)
    h = h.replace(" ", "")
    if len(h) == 4 and h[1] == "(" and h[3] == ")":
      n, v = h[0], h[2]
    elif len(h) == 1 and h.isalpha() and h != "y":
      n = h
  r = comp(s, [k for k in UF if k != n])
  vs = vars_(r)
  if vs and vs != [v]:
    if len(vs) == 1:
      v = vs[0]
    else:
      raise ValueError("one variable only")
  UF[n] = (r, v, s)
  P("Stored " + n + "(" + v + ") = " + s)
  return n


def pick():
  # choose a stored function (define one if none)
  if not UF:
    return define()
  ks = sorted(UF.keys())
  if len(ks) == 1:
    return ks[0]
  while True:
    n = ask("Function (" + "/".join(ks) + "): ")
    if n in UF:
      return n
    if "=" in n or len(n) > 1:
      return define(n)
    C.err("not defined")


def fx(n):
  u = UF[n]
  return f1(u[0], u[1])


def u_def():
  define()
  if len(UF) > 1:
    P("Defined: " + ", ".join(sorted(UF.keys())))


def u_eval():
  if not UF:
    define()
  P("e.g. f(3), f(g(2)), 2f(1)-g(0)")
  while True:
    s = ask("> ")
    try:
      P("  = " + ex(C.ev(comp(s, UF))))
    except C.Back:
      raise
    except Exception as e:
      C.err(str(e))


def u_table():
  n = pick()
  f = fx(n)
  a = num("start x=")
  d = num("step=")
  k = int(num("rows="))
  v = UF[n][1]
  P(" " + v + "     | " + n + "(" + v + ")")
  for i in range(min(k, 40)):
    x = a + i * d
    y = f(x)
    P(" " + fmt(x) + " " * max(1, 6 - len(fmt(x))) + "| " +
      ("undef" if y is None else fmt(y)))


def u_zero():
  n = pick()
  g = __import__("satgen")
  g.solve1(UF[n][2], "0", UF[n][1])


def u_solve():
  n = pick()
  k = ask(n + "(" + UF[n][1] + ") = ")
  g = __import__("satgen")
  g.solve1(UF[n][2], k, UF[n][1])


def expo(f):
  # f(x) = a*b^x + k ?  returns (a,b,k) or None
  try:
    d0 = f(1) - f(0)
    d1 = f(2) - f(1)
    if d0 == 0 or d1 == 0:
      return None
    b = d1 / d0
    if b <= 0 or abs(b - 1) < 1e-9:
      return None
    a = d0 / (b - 1)
    k = f(0) - a
    for t in (-1.5, 0.7, 3.2):
      if abs(a * b ** t + k - f(t)) > 1e-7 * (1 + abs(f(t))):
        return None
    return snap(a), snap(b), snap(k)
  except Exception:
    return None


def u_inv():
  n = pick()
  f = fx(n)
  v = UF[n][1]
  c = polyfit(f)
  P("Steps: y = f(x), swap x,y,")
  P("solve for y")
  if c is not None and len(c) == 2:
    m, b = c
    P(n + "(x) = " + pstr(c))
    P("x = " + pstr([m, 0], "y") + (" + " if b >= 0 else " - ") + coef(abs(b)))
    if m != 1:
      P(n + "⁻¹(x) = (x " + ("- " if b >= 0 else "+ ") + coef(abs(b)) + ")/" + coef(m))
    P(n + "⁻¹(x) = " + pstr([1 / m, -b / m]))
  elif c is not None and len(c) == 3:
    a, b, cc = c
    h = -b / (2 * a)
    k = cc - b * b / (4 * a)
    P("Quadratic: not one-to-one")
    P("Restrict x≥" + coef(h) + " (or x≤):")
    P(n + "⁻¹(x) = " + coef(h) + " ± √((x" + ("-" if k >= 0 else "+") +
      coef(abs(k)) + ")/" + coef(a) + ")")
  else:
    e = expo(f)
    if e:
      a, b, k = e
      P(n + "(x) = " + coef(a) + "*" + coef(b) + "^x" + ("" if not k else " + " + coef(k)))
      P(n + "⁻¹(x) = log_" + coef(b) + "((x" + ("" if not k else "-" + coef(k)) +
        ")/" + coef(a) + ")")
    else:
      P("No formula; numeric value:")
  try:
    y0 = num("Value: " + n + "⁻¹(y), y=")
  except C.Back:
    return
  r = UF[n][0]
  cc, rr, bb = rroots(f1(r + [("n", y0), ("o", "-")], v))
  if not rr:
    P("no x gives " + fmt(y0))
  for x in rr[:6]:
    show(n + "⁻¹(" + fmt(y0) + ")", x)


def u_comp():
  if len(UF) < 2:
    P("Define f and g first")
    define()
    define()
  P("Defined: " + ", ".join(sorted(UF.keys())))
  s = ask("Outer, inner (e.g. f,g): ")
  a, b = [t.strip() for t in s.split(",")]
  if a not in UF or b not in UF:
    C.err("not defined")
    return
  ra = UF[b][0]
  e = a + "(" + b + "(x))"
  r = comp(e, UF)
  c = polyfit(f1(r, "x"))
  P(e + " :")
  P(" replace " + UF[a][1] + " in " + a + " by " + b + "(x)")
  if c is not None:
    P(" = " + pstr(c))
  else:
    P(" = " + UF[a][2].replace(UF[a][1], "(" + UF[b][2] + ")"))
  try:
    x = num("Evaluate at x=")
  except C.Back:
    return
  g = ev(ra, {UF[b][1]: x})
  P(b + "(" + fmt(x) + ") = " + ex(g))
  show(a + "(" + fmt(g) + ")", ev(UF[a][0], {UF[a][1]: g}))


def u_rate():
  n = pick()
  f = fx(n)
  a = num("a=")
  b = num("b=")
  fa, fb = f(a), f(b)
  if fa is None or fb is None or a == b:
    C.err("undefined")
    return
  P("Avg rate = (f(b)-f(a))/(b-a)")
  P(" = (" + fmt(fb) + " - " + fmt(fa) + ")/(" + fmt(b) + " - " + fmt(a) + ")")
  show(" ", (fb - fa) / (b - a))
  P("(slope of secant line)")


def u_dom():
  n = pick()
  r, v = UF[n][0], UF[n][1]
  d = domain(r, v)
  P("Domain: " + ivstr(d, v)[0])
  P("  " + ivstr(d, v)[1])
  conds_ = conds(r)
  for e, k in conds_[:4]:
    P({"ne0": "denominator ≠ 0", "ge0": "radicand ≥ 0",
       "gt0": "log argument > 0"}[k])
  rng(n)


def rng(n):
  f = fx(n)
  c = polyfit(f)
  if c is not None:
    if len(c) <= 1:
      P("Range: {" + coef(c[0] if c else 0) + "}")
    elif len(c) % 2 == 0:
      P("Range: all real numbers")
    elif len(c) == 3:
      a, b, cc = c
      k = cc - b * b / (4 * a)
      P("Range: y " + ("≥ " if a > 0 else "≤ ") + coef(k))
    return
  e = expo(f)
  if e:
    a, b, k = e
    P("Range: y " + (">" if a > 0 else "<") + " " + coef(k))
    return
  # vertical asymptote -> unbounded
  for p in crit(UF[n][0], UF[n][1]):
    for q in (p - 1e-7, p + 1e-7):
      y = f(q)
      if y is not None and abs(y) > 1e5:
        P("Range: unbounded (asymptote")
        P(" at x = " + coef(p) + ")")
        return
  # numeric estimate
  lo = hi = None
  for i in range(-400, 401):
    y = f(i / 4)
    if y is not None:
      lo = y if lo is None or y < lo else lo
      hi = y if hi is None or y > hi else hi
  if lo is not None:
    P("Range ≈ [" + fmt(lo) + ", " + fmt(hi) + "]")
    P("(sampled on -100..100)")


def u_an():
  n = pick()
  f = fx(n)
  v = UF[n][1]
  c = polyfit(f)
  y0 = f(0)
  if c is not None and len(c) == 2:
    m, b = c
    P("LINEAR: " + pstr(c, v))
    P("slope = " + ex(m) + " (rate)")
    P("y-int = " + coef(b) + " (start)")
    P(("increasing" if m > 0 else "decreasing" if m < 0 else "constant"))
    if m:
      P("zero: " + v + " = " + ex(-b / m))
  elif c is not None and len(c) == 3:
    a = __import__("satadv")
    a.quad(c[0], c[1], c[2], v)
    return
  elif c is not None:
    P("POLYNOMIAL deg %d" % (len(c) - 1))
    P(pstr(c, v))
    rr = realr(proots(c))
    P("zeros: " + ", ".join([coef(x) for x in rr]))
    P("end: " + ("up" if c[0] > 0 else "down") + " as " + v + "→∞")
  else:
    e = expo(f)
    if e:
      a, b, k = e
      P("EXPONENTIAL: a*b^" + v + "+k")
      P("a=" + coef(a) + " b=" + coef(b) + " k=" + coef(k))
      P(("GROWTH " if b > 1 else "DECAY ") + fmt(abs(b - 1) * 100) + "% per unit")
      P("initial f(0) = " + coef(a + k))
      P("asymptote y = " + coef(k))
    else:
      P("General function")
      cc, rr, bb = rroots(f)
      P("zeros: " + (", ".join([coef(x) for x in rr[:6]]) or "none found"))
  if y0 is not None:
    P("y-intercept (0, " + coef(y0) + ")")
  rng(n)


def u_fit():
  k = C.menu("FIT", ["Linear 2 pts", "Exponential 2 pts",
                     "Quadratic 3 pts", "Check table"])
  if k == 0:
    raise C.Back()
  C.hdr("Fit")
  if k == 4:
    xs = C.nums("x values=")
    ys = C.nums("y values=", len(xs))
    d = [ys[i + 1] - ys[i] for i in range(len(ys) - 1)]
    P("Differences: " + ", ".join([fmt(x) for x in d]))
    if max(d) - min(d) < 1e-9:
      P("Constant diff -> LINEAR")
    elif min(ys) > 0 or max(ys) < 0:
      q = [ys[i + 1] / ys[i] for i in range(len(ys) - 1)]
      P("Ratios: " + ", ".join([fmt(x) for x in q]))
      if max(q) - min(q) < 1e-9:
        P("Constant ratio -> EXPONENTIAL")
    d2 = [d[i + 1] - d[i] for i in range(len(d) - 1)]
    if d2 and max(d2) - min(d2) < 1e-9 and d2[0]:
      P("Const 2nd diff -> QUADRATIC")
    return
  pts = [nums("x%d,y%d=" % (i + 1, i + 1), 2) for i in range(2 if k < 3 else 3)]
  (x1, y1), (x2, y2) = pts[0], pts[1]
  if k == 1:
    if x1 == x2:
      C.err("same x")
      return
    m = (y2 - y1) / (x2 - x1)
    P("f(x) = " + pstr([m, y1 - m * x1]))
  elif k == 2:
    if y1 * y2 <= 0 or x1 == x2:
      C.err("y must have same sign")
      return
    b = (y2 / y1) ** (1 / (x2 - x1))
    a = y1 / b ** x1
    P("b = (y2/y1)^(1/(x2-x1))")
    P("f(x) = " + coef(snap(a)) + "*(" + coef(snap(b)) + ")^x")
    P(("growth " if b > 1 else "decay ") + fmt(abs(b - 1) * 100) + "%")
  else:
    s = gauss([[x * x, x, 1] for x, y in pts], [y for x, y in pts])
    if s[0] != "one":
      C.err("points not valid")
      return
    P("f(x) = " + pstr([snap(t) for t in s[1]]))


def run():
  C.loop("FUNCTIONS", ["Define f,g,h", "Evaluate", "Table",
                       "Zeros", "Solve f(x)=k", "Inverse",
                       "Composition", "Avg rate", "Domain/Range",
                       "Analyze", "Fit points"],
         [u_def, u_eval, u_table, u_zero, u_solve, u_inv, u_comp,
          u_rate, u_dom, u_an, u_fit])
