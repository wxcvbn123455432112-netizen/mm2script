# satalg.py - 1. ALGEBRA: linear equations, slope, lines,
# intercepts, midpoint/distance, linear inequalities,
# literal equations.
import math
import satcore as C
from satcore import P, ask, num, nums, show, fmt, ex, comp, ev, vars_
from satnum import *


def a_lin():
  P("e.g. 3(x-2)+x/2 = 5 - x")
  L, R = lhs(ask("Eq: "))
  r = diff(L, R)
  vs = vars_(r)
  if len(vs) != 1:
    C.err("need exactly 1 variable")
    return
  v = vs[0]
  c = polyfit(f1(r, v))
  if c is None or len(c) > 2:
    C.err("not linear - use 14 Eq.Solver")
    return
  P("1) Move all terms left:")
  P("  (" + L + ")-(" + R + ")=0")
  P("2) Simplify: " + pstr(c, v) + " = 0")
  if len(c) < 2:
    if not c:
      P("0 = 0 always true")
      P("=> INFINITELY many solutions")
    else:
      P(coef(c[0]) + " = 0 is false")
      P("=> NO solution")
    return
  a, b = c
  P("3) " + pstr([a, 0], v) + " = " + coef(-b))
  P("4) Divide by " + coef(a))
  x = -b / a
  show(v, x)
  P("Check: both sides = " + fmt(ev(comp(L), {v: x})))


def stdf(ic):
  # "Ax + By = C" text from integers [A, B, C]
  A, B, K = ic
  s = pstr([A, 0], "x") if A else ""
  if B:
    t = pstr([B, 0], "y")
    s = (s + (" + " + t if B > 0 else " - " + t[1:])) if s else t
  return s + " = " + str(K)


def line(a, b, c, pt=None):
  # print everything about line a x + b y + c = 0
  if a == 0 and b == 0:
    P("Not a line")
    return
  ic = intpoly([a, b, -c])
  if ic:
    if ic[0] < 0 or (ic[0] == 0 and ic[1] < 0):
      ic = [-v for v in ic]
    P("Standard: " + stdf(ic))
  if b == 0:
    x0 = -c / a
    P("Vertical line: x = " + coef(x0))
    P("Slope: undefined")
    P("x-int: (" + coef(x0) + ", 0); no y-int")
    return
  m = -a / b
  k = -c / b
  P("Slope m = " + ex(m))
  P("Slope-int: y = " + pstr([m, k]))
  P("y-int: (0, " + coef(k) + ")")
  if m == 0:
    P("Horizontal: no x-int" if k else "x-axis itself")
  else:
    P("x-int: (" + coef(-k / m) + ", 0)")
  if pt:
    P("Point-slope:")
    q = coef(m)
    if "/" in q:
      q = "(" + q + ")"
    P(" y - " + coef(pt[1]) + " = " + q + "(x - " + coef(pt[0]) + ")")
  if m:
    P("Perp. slope = " + ex(-1 / m))
  P("Rise/run: " + ("up" if m > 0 else "down" if m < 0 else "flat"))


def a_slope():
  x1, y1 = nums("x1,y1=", 2)
  x2, y2 = nums("x2,y2=", 2)
  P("m = (y2-y1)/(x2-x1)")
  P("  = (%s-%s)/(%s-%s)" % (fmt(y2), fmt(y1), fmt(x2), fmt(x1)))
  if x2 == x1:
    P("x2=x1: slope UNDEFINED")
    P("Line: x = " + coef(x1))
    return
  P("m = " + C.ratio(y2 - y1, x2 - x1))


def a_2pts():
  x1, y1 = nums("x1,y1=", 2)
  x2, y2 = nums("x2,y2=", 2)
  if x1 == x2 and y1 == y2:
    C.err("same point")
    return
  P("m = (y2-y1)/(x2-x1)")
  # (y2-y1)x - (x2-x1)y + c = 0 through (x1,y1)
  a = y2 - y1
  b = -(x2 - x1)
  line(a, b, -(a * x1 + b * y1), (x1, y1))
  dist(x1, y1, x2, y2)


def a_ptslope():
  m = num("slope m=")
  x1, y1 = nums("point x1,y1=", 2)
  P("y - y1 = m(x - x1)")
  line(m, -1, y1 - m * x1, (x1, y1))


def a_eq():
  P("e.g. 3x+2y=12, y=2x-1, x=4")
  L, R = lhs(ask("Line: "))
  r = diff(L, R)
  t = aff(r, ["x", "y"])
  if t is None or vars_(r) not in (["x"], ["y"], ["x", "y"]):
    C.err("not a linear x,y equation")
    return
  (a, b), c = t
  line(a, b, c)


def a_parperp():
  P("Given line, e.g. y=3x+1")
  L, R = lhs(ask("Line: "))
  t = aff(diff(L, R), ["x", "y"])
  if t is None:
    C.err("not linear")
    return
  (a, b), c = t
  x1, y1 = nums("through x1,y1=", 2)
  P("-- Parallel (same slope) --")
  line(a, b, -(a * x1 + b * y1), (x1, y1))
  C.pause()
  P("-- Perpendicular --")
  P("(slopes multiply to -1)")
  line(b, -a, -(b * x1 - a * y1), (x1, y1))


def dist(x1, y1, x2, y2):
  P("Midpoint ((x1+x2)/2,(y1+y2)/2)")
  P(" = (" + coef((x1 + x2) / 2) + ", " + coef((y1 + y2) / 2) + ")")
  d2 = (x2 - x1) ** 2 + (y2 - y1) ** 2
  P("Dist = √((Δx)²+(Δy)²) = √" + coef(d2))
  P(" = " + ex(math.sqrt(d2)))


def a_mid():
  x1, y1 = nums("x1,y1=", 2)
  x2, y2 = nums("x2,y2=", 2)
  dist(x1, y1, x2, y2)
  P("If M is midpoint, other end")
  P(" = (2Mx - x1, 2My - y1)")


def a_ineq():
  P("e.g. 3 - 2x < 7, 1<2x+3<=9")
  s = ask("Ineq: ")
  p, o = rel(s)
  if not o or "=" in o:
    C.err("use < > <= >=")
    return
  r = diff(p[0], p[1])
  vs = vars_(r)
  if len(vs) != 1:
    C.err("need 1 variable")
    return
  v = vs[0]
  segs = None
  for i in range(len(o)):
    L, R = p[i], p[i + 1]
    c = polyfit(f1(diff(L, R), v))
    if c and len(c) == 2:
      a, b = c
      P(pstr(c, v) + " " + o[i] + " 0")
      P(pstr([a, 0], v) + " " + o[i] + " " + coef(-b))
      if a < 0:
        P("Divide by " + coef(a) + " (<0):")
        P("FLIP the inequality sign")
    sg, rr = isolve(L, o[i], R, v)
    segs = sg if segs is None else isect(segs, sg)
  a, b = ivstr(segs, v)
  P("Solution: " + b)
  P("Interval: " + a)


def a_point():
  P("Line e.g. y=2x+3")
  L, R = lhs(ask("Line: "))
  r = diff(L, R)
  t = aff(r, ["x", "y"])
  if t is None:
    C.err("not linear")
    return
  (a, b), c = t
  P("Enter x OR y (other ?)")
  sx = ask("x=")
  sy = ask("y=")
  if sx == "?" and b:
    y = C.val(sy)
    show("x", (-c - b * y) / a) if a else P("no x (horizontal)")
  elif sy == "?":
    x = C.val(sx)
    show("y", (-c - a * x) / b) if b else P("no y (vertical)")
  else:
    x, y = C.val(sx), C.val(sy)
    d = a * x + b * y + c
    P("Point is " + ("ON" if abs(d) < 1e-9 else "NOT on") + " the line")
    if b:
      P("Line gives y = " + fmt((-c - a * x) / b))


def a_lit():
  P("Literal eq e.g. A=1/2bh")
  P("Solve for one variable")
  L, R = lhs(ask("Eq: "))
  r = diff(L, R)
  vs = vars_(r)
  P("Vars: " + ",".join(vs))
  u = ask("Solve for: ")
  if u not in vs:
    C.err("not in equation")
    return
  V = {}
  for v in vs:
    if v != u:
      V[v] = num(v + "=")

  def f(x):
    V[u] = x
    try:
      return ev(r, V)
    except Exception:
      return None
  c, rr, b = rroots(f)
  if not rr:
    P("No real solution")
  for x in rr:
    show(u, x)


def run():
  C.loop("ALGEBRA", ["Linear eq", "Slope 2 pts", "Line 2 pts",
                     "Point-slope", "Line from eq", "Parallel/Perp",
                     "Midpt/Dist", "Linear ineq", "Find x or y",
                     "Literal eq"],
         [a_lin, a_slope, a_2pts, a_ptslope, a_eq, a_parperp, a_mid,
          a_ineq, a_point, a_lit])
