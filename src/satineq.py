# satineq.py - 5. INEQUALITIES
# linear, compound, quadratic (sign chart), absolute value,
# rational/radical (via engine), interval notation,
# boundary points, 2-variable inequalities, point checks.
import satcore as C
from satcore import P, ask, num, nums, show, fmt, ex, ev, vars_, rel
from satnum import *

FLIP = {"<": ">", ">": "<", "<=": ">=", ">=": "<="}


def getin(p="Ineq: "):
  s = ask(p)
  pp, o = rel(s)
  if not o or "=" in o:
    raise ValueError("use < > <= >=")
  vs = []
  for x in pp:
    for v in vars_(C.comp(x)):
      if v not in vs:
        vs.append(v)
  return pp, o, vs


def result(segs, rr, v):
  a, b = ivstr(segs, v)
  if rr:
    P("Boundary pts: " + ", ".join([coef(x) for x in rr[:8]]))
  P("Solution: " + b)
  P("Interval: " + a)
  # number line hint
  for lo, hi, il, ih in segs[:3]:
    if lo is not None:
      P("  " + ("closed" if il else "open") + " dot " + coef(lo) +
        ("" if lo == hi else " shade right"))
    if hi is not None and hi != lo:
      P("  " + ("closed" if ih else "open") + " dot " + coef(hi) + " shade left")


def i_gen():
  P("Any 1-var: 2x-3<7, x^2>=4,")
  P("|x-2|<5, 1<=3x+1<10, 1/x>2")
  pp, o, vs = getin()
  if len(vs) != 1:
    if len(vs) == 2 and len(o) == 1:
      two(pp[0], o[0], pp[1])
      return
    C.err("need 1 variable")
    return
  v = vs[0]
  seg = None
  rr = []
  for i in range(len(o)):
    sg, q = isolve(pp[i], o[i], pp[i + 1], v)
    rr += q
    seg = sg if seg is None else isect(seg, sg)
  result(seg, rr, v)


def i_lin():
  P("e.g. 5 - 2x >= 3x + 20")
  pp, o, vs = getin()
  if len(vs) != 1 or len(o) != 1:
    C.err("one inequality, 1 var")
    return
  v = vs[0]
  c = polyfit(f1(diff(pp[0], pp[1]), v))
  if c is None or len(c) != 2:
    C.err("not linear")
    return
  a, b = c
  op = o[0]
  P("1) " + pstr(c, v) + " " + op + " 0")
  P("2) " + pstr([a, 0], v) + " " + op + " " + coef(-b))
  if a < 0:
    op = FLIP[op]
    P("3) ÷ " + coef(a) + " < 0: FLIP sign")
  else:
    P("3) ÷ " + coef(a))
  P("=> " + v + " " + op.replace("<=", "≤").replace(">=", "≥") + " " + ex(-b / a))
  sg, rr = isolve(pp[0], o[0], pp[1], v)
  P("Interval: " + ivstr(sg, v)[0])


def i_quad():
  P("e.g. x^2-5x+6 <= 0")
  pp, o, vs = getin()
  if len(vs) != 1 or len(o) != 1:
    C.err("one inequality, 1 var")
    return
  v = vs[0]
  r = diff(pp[0], pp[1])
  f = f1(r, v)
  c = polyfit(f)
  if c is None:
    C.err("not polynomial - use 1")
    return
  P("1) " + pstr(c, v) + " " + o[0] + " 0")
  rr = realr(proots(c)) if len(c) > 1 else []
  P("2) Roots: " + (", ".join([ex(x) for x in rr]) if rr else "none"))
  P("3) Sign chart:")
  pts = [None] + rr + [None]
  for i in range(len(pts) - 1):
    lo, hi = pts[i], pts[i + 1]
    if lo is None and hi is None:
      t = 0
    elif lo is None:
      t = hi - 1
    elif hi is None:
      t = lo + 1
    else:
      t = (lo + hi) / 2
    y = f(t)
    P("  (" + ("-∞" if lo is None else coef(lo)) + "," +
      ("∞" if hi is None else coef(hi)) + "): " + ("+" if y > 0 else "-"))
  sg, q = isolve(pp[0], o[0], pp[1], v)
  result(sg, q, v)


def i_abs():
  P("|ax + b| (op) c")
  a, b, c = nums("a,b,c=", 3)
  op = ask("op (< <= > >=): ")
  if op not in FLIP:
    C.err("bad operator")
    return
  P("|" + pstr([a, b]) + "| " + op + " " + coef(c))
  if c < 0:
    P("c<0: |..| is never negative")
  elif op[0] == "<":
    P("Rule |u|<c  =>  -c < u < c")
    P(coef(-c) + " " + op + " " + pstr([a, b]) + " " + op + " " + coef(c))
  else:
    P("Rule |u|>c  =>  u<-c OR u>c")
    P(pstr([a, b]) + " " + FLIP[op] + " " + coef(-c) + "  or")
    P(pstr([a, b]) + " " + op + " " + coef(c))
  L = "abs(" + fmt(a) + "x+(" + fmt(b) + "))"
  sg, rr = isolve(L, op, fmt(c), "x")
  result(sg, rr, "x")


def two(L, op, R):
  # 2-variable linear inequality: boundary & shading
  r = diff(L, R)
  t = aff(r, ["x", "y"])
  if t is None:
    C.err("only linear in x,y")
    return
  (a, b), c = t
  # a x + b y + c op 0
  if b:
    if b < 0:
      op2 = FLIP[op]
    else:
      op2 = op
    P("y " + op2 + " " + pstr([-a / b, -c / b]))
    P("Boundary y = " + pstr([-a / b, -c / b]))
    P(("Solid" if "=" in op else "Dashed") + " line")
    P("Shade " + ("ABOVE" if op2[0] == ">" else "BELOW"))
  else:
    op2 = FLIP[op] if a < 0 else op
    P("x " + op2 + " " + coef(-c / a))
    P(("Solid" if "=" in op else "Dashed") + " vertical line")
    P("Shade " + ("RIGHT" if op2[0] == ">" else "LEFT"))
  P("Test (0,0): " + ("IN" if holds(c, op) else "NOT in") + " region")


def i_two():
  P("e.g. y > 2x - 3, 3x+2y<=6")
  pp, o, vs = getin()
  if len(o) != 1:
    C.err("one inequality")
    return
  two(pp[0], o[0], pp[1])


def i_pt():
  P("Inequalities separated by ;")
  P("e.g. y>2x-1; y<=-x+5")
  s = ask("> ")
  x, y = nums("point x,y=", 2)
  ok = True
  for e in s.split(";"):
    if not e.strip():
      continue
    pp, o = rel(e)
    good = True
    for i in range(len(o)):
      d = ev(diff(pp[i], pp[i + 1]), {"x": x, "y": y})
      if not holds(d, o[i]):
        good = False
    P(e.strip() + ": " + ("yes" if good else "NO"))
    ok = ok and good
  P("Point " + ("IS" if ok else "is NOT") + " a solution")


def run():
  C.loop("INEQUALITIES", ["Solve any", "Linear steps",
                          "Quadratic", "Absolute val",
                          "2-var (graph)", "Check point"],
         [i_gen, i_lin, i_quad, i_abs, i_two, i_pt])
