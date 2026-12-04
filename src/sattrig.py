# sattrig.py - 7. TRIGONOMETRY
# deg/rad mode, sin/cos/tan (+csc/sec/cot), inverses,
# SOH-CAH-TOA right-triangle solver, 30-60-90 & 45-45-90,
# ratio -> other ratios, complementary angles, conversion,
# law of sines/cosines, unit circle, trig equations.
import math
import satcore as C
from satcore import P, ask, num, nums, show, fmt, ex

PI = math.pi


def r(d):
  return d * PI / 180


def t_mode():
  C.DEG = 0 if C.DEG else 1
  P("Mode: " + ("DEGREES" if C.DEG else "RADIANS"))


def angin(p):
  # read an angle in the current mode, return degrees
  a = num(p + ("(deg)=" if C.DEG else "(rad)="))
  return a if C.DEG else a * 180 / PI


def angout(lbl, d):
  # show an angle given in degrees in both units
  P(lbl + " = " + fmt(d) + "° = " + (C.exact(d * PI / 180) or fmt(d * PI / 180)) + " rad")


def t_eval():
  d = angin("angle ")
  x = r(d)
  s, c = math.sin(x), math.cos(x)
  if abs(s) < 1e-13:
    s = 0.0
  if abs(c) < 1e-13:
    c = 0.0
  show("sin", s)
  show("cos", c)
  P("tan = " + ("undefined" if c == 0 else ex(s / c)))
  P("csc = " + ("undefined" if s == 0 else ex(1 / s)))
  P("sec = " + ("undefined" if c == 0 else ex(1 / c)))
  P("cot = " + ("undefined" if s == 0 else ex(c / s)))
  ref(d)


def ref(d):
  d = d % 360
  q = 1 + int(d // 90) if d % 90 else 0
  if q:
    rr = [d, 180 - d, d - 180, 360 - d][q - 1]
    P("Quadrant " + "I II III IV".split()[q - 1] + ", ref angle " + fmt(rr) + "°")
    P("Positive: " + ["all", "sin", "tan", "cos"][q - 1])
  else:
    P("Quadrantal angle (on an axis)")


def t_inv():
  v = num("value=")
  for n, f in (("sin⁻¹", math.asin), ("cos⁻¹", math.acos)):
    if -1 <= v <= 1:
      angout(n, f(v) * 180 / PI)
    else:
      P(n + ": undefined (|v|>1)")
  angout("tan⁻¹", math.atan(v) * 180 / PI)
  P("Principal values; sin also")
  P("true at 180°-θ, cos at 360°-θ")


def t_right():
  P("Right angle at C. Legs a,b")
  P("hypotenuse c; A opp a, B opp b")
  P("Give 2 values (one a side),")
  P("? for unknowns")
  V = {}
  for n in ("a", "b", "c", "A", "B"):
    s = ask(n + "=")
    if s != "?":
      V[n] = C.val(s)
      if n in "AB" and not C.DEG:
        V[n] *= 180 / PI
  if "B" in V and "A" not in V:
    V["A"] = 90 - V["B"]
    P("A = 90 - B = " + fmt(V["A"]))
  a, b, c, A = V.get("a"), V.get("b"), V.get("c"), V.get("A")
  if A is not None:
    if not 0 < A < 90:
      C.err("angle must be 0-90°")
      return
    x = r(A)
    if a is not None:
      P("SOH: c = a/sin A")
      c = a / math.sin(x)
      P("TOA: b = a/tan A")
      b = a / math.tan(x)
    elif b is not None:
      P("CAH: c = b/cos A")
      c = b / math.cos(x)
      P("TOA: a = b·tan A")
      a = b * math.tan(x)
    elif c is not None:
      P("SOH: a = c·sin A")
      a = c * math.sin(x)
      P("CAH: b = c·cos A")
      b = c * math.cos(x)
    else:
      C.err("need a side")
      return
  else:
    if a is not None and b is not None:
      P("c = √(a²+b²)")
      c = math.sqrt(a * a + b * b)
    elif a is not None and c is not None and c > a:
      P("b = √(c²-a²)")
      b = math.sqrt(c * c - a * a)
    elif b is not None and c is not None and c > b:
      P("a = √(c²-b²)")
      a = math.sqrt(c * c - b * b)
    else:
      C.err("need 2 valid sides")
      return
    P("TOA: A = tan⁻¹(a/b)")
    A = math.atan2(a, b) * 180 / PI
  show("a", a)
  show("b", b)
  show("c", c)
  angout("A", A)
  angout("B", 90 - A)
  P("sin A = a/c = " + C.ratio(a, c))
  P("cos A = b/c = " + C.ratio(b, c))
  P("tan A = a/b = " + C.ratio(a, b))
  show("Area ab/2", a * b / 2)


def t_spec():
  k = C.menu("SPECIAL", ["30-60-90", "45-45-90"])
  if k == 0:
    raise C.Back()
  C.hdr("Special right triangle")
  if k == 1:
    P("Sides x : x√3 : 2x")
    P("(opp 30° : opp 60° : hyp)")
    w = C.menu("KNOWN SIDE", ["short (opp 30)", "long (opp 60)", "hypotenuse"])
    if w == 0:
      raise C.Back()
    v = num("length=", 1)
    x = [v, v / math.sqrt(3), v / 2][w - 1]
    show("short x", x)
    show("long x√3", x * math.sqrt(3))
    show("hyp 2x", 2 * x)
  else:
    P("Sides x : x : x√2")
    w = C.menu("KNOWN SIDE", ["leg", "hypotenuse"])
    if w == 0:
      raise C.Back()
    v = num("length=", 1)
    x = v if w == 1 else v / math.sqrt(2)
    show("legs x", x)
    show("hyp x√2", x * math.sqrt(2))
  show("Area", x * x * (math.sqrt(3) if k == 1 else 1) / 2)


def t_ratio():
  P("Known ratio of acute angle A")
  k = C.menu("GIVEN", ["sin A", "cos A", "tan A"])
  if k == 0:
    raise C.Back()
  v = num(["sin", "cos", "tan"][k - 1] + " A=", 1)
  # build triangle: opp, adj, hyp
  if k == 1:
    if v >= 1:
      C.err("need 0<sin<1")
      return
    o, h = v, 1.0
    a = math.sqrt(1 - v * v)
  elif k == 2:
    if v >= 1:
      C.err("need 0<cos<1")
      return
    a, h = v, 1.0
    o = math.sqrt(1 - v * v)
  else:
    o, a = v, 1.0
    h = math.sqrt(1 + v * v)
  P("Triangle: opp, adj, hyp=√(o²+a²)")
  for n, x in (("sin", o / h), ("cos", a / h), ("tan", o / a),
               ("csc", h / o), ("sec", h / a), ("cot", a / o)):
    show(n + " A", x)
  P("Complement B=90-A:")
  P("sin B = cos A = " + (C.exact(a / h) or fmt(a / h)))
  angout("A", math.atan2(o, a) * 180 / PI)


def t_comp():
  P("sin x = cos(90°-x)")
  P("cos x = sin(90°-x)")
  P("tan x = 1/tan(90°-x)")
  d = angin("x ")
  show("90°-x (deg)", 90 - d)
  show("sin x = cos(90-x)", math.sin(r(d)))
  P("If sin a = cos b then")
  P("a + b = 90° (acute)")


def t_conv():
  k = C.menu("CONVERT", ["deg -> rad", "rad -> deg"])
  if k == 0:
    raise C.Back()
  C.hdr("Convert")
  if k == 1:
    d = num("degrees=")
    P("rad = deg × π/180")
    show("rad", d * PI / 180)
  else:
    x = num("radians (pi ok)=")
    P("deg = rad × 180/π")
    show("deg", x * 180 / PI)


def t_any():
  P("Sides a,b,c opposite A,B,C")
  P("? for unknown (need 3 known)")
  V = {}
  for n in ("a", "b", "c", "A", "B", "C"):
    s = ask(n + "=")
    if s != "?":
      V[n] = C.val(s) * (1 if n.islower() or C.DEG else 180 / PI)
  s = [V.get("a"), V.get("b"), V.get("c")]
  g = [V.get("A"), V.get("B"), V.get("C")]
  ns = [x for x in s if x is not None]
  ng = [x for x in g if x is not None]
  if len(ng) == 2:
    i = g.index(None)
    g[i] = 180 - sum(ng)
    P("Angle sum 180°")
  if len(ns) == 3:
    P("Law of cosines")
    for i in range(3):
      p, q, t = s[(i + 1) % 3], s[(i + 2) % 3], s[i]
      cv = (p * p + q * q - t * t) / (2 * p * q)
      if abs(cv) > 1:
        C.err("not a triangle")
        return
      g[i] = math.acos(cv) * 180 / PI
  elif len(ns) == 2 and None not in g:
    P("Law of sines a/sinA = b/sinB")
    k = [s[i] / math.sin(r(g[i])) for i in range(3) if s[i] is not None][0]
    s = [k * math.sin(r(g[i])) for i in range(3)]
  elif len(ns) == 2:
    i = s.index(None)
    if g[i] is not None:
      P("Law of cosines (SAS)")
      p, q = s[(i + 1) % 3], s[(i + 2) % 3]
      s[i] = math.sqrt(p * p + q * q - 2 * p * q * math.cos(r(g[i])))
      for j in range(3):
        if j != i:
          p, q, t = s[(j + 1) % 3], s[(j + 2) % 3], s[j]
          g[j] = math.acos((p * p + q * q - t * t) / (2 * p * q)) * 180 / PI
    else:
      P("SSA (law of sines, 1st sol.)")
      j = [k for k in range(3) if g[k] is not None and s[k] is not None]
      if not j:
        C.err("need a side-angle pair")
        return
      j = j[0]
      k = s[j] / math.sin(r(g[j]))
      o = [m for m in range(3) if m != j and s[m] is not None][0]
      sv = s[o] / k
      if sv > 1:
        P("No triangle exists")
        return
      g[o] = math.asin(sv) * 180 / PI
      if sv < 1 and g[j] + 180 - g[o] < 180:
        P("(2nd: " + fmt(180 - g[o]) + "° also possible)")
      g[i] = 180 - g[j] - g[o]
      s[i] = k * math.sin(r(g[i]))
  elif len(ns) == 1 and None not in g:
    P("Law of sines")
    j = [m for m in range(3) if s[m] is not None][0]
    k = s[j] / math.sin(r(g[j]))
    s = [k * math.sin(r(g[m])) for m in range(3)]
  else:
    C.err("not enough data")
    return
  for i in range(3):
    show("abc"[i], s[i])
  for i in range(3):
    angout("ABC"[i], g[i])
  show("Area ½ab sinC", s[0] * s[1] * math.sin(r(g[2])) / 2)


def t_unit():
  d = angin("angle ")
  P("Point on unit circle:")
  P("(cos θ, sin θ)")
  x, y = math.cos(r(d)), math.sin(r(d))
  P("= (" + (C.exact(x) or fmt(x)) + ", " + (C.exact(y) or fmt(y)) + ")")
  ref(d)
  P("Coterminal: " + fmt(d + 360) + "°, " + fmt(d - 360) + "°")


def t_eq():
  P("e.g. 2sin(x)=1, tan(x)=√3")
  g = __import__("satgen")
  L, R = g.lhs(ask("Eq: "))
  vs = C.vars_(g.diff(L, R))
  if len(vs) != 1:
    C.err("one variable")
    return
  g.solve1(L, R, vs[0])


def run():
  C.loop("TRIG " + ("DEG" if C.DEG else "RAD"),
         ["Deg/Rad mode", "sin cos tan", "Inverse", "Right tri",
          "30-60-90/45", "Given ratio", "Complement", "Deg<->Rad",
          "Any triangle", "Unit circle", "Trig eq."],
         [t_mode, t_eval, t_inv, t_right, t_spec, t_ratio, t_comp,
          t_conv, t_any, t_unit, t_eq])
