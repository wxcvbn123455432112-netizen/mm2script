# satcirc.py - 8. CIRCLES
# r/d/C/A from any one, arc length, sector area, central &
# inscribed angles, tangents, chords, equation of a circle,
# center & radius from an equation (completing the square),
# point position, formula solver.
import math
import satcore as C
from satcore import P, ask, num, nums, show, fmt, ex, ev, vars_
from satnum import fsolve, lhs, diff, coef, snap

PI = math.pi


def c_any():
  k = C.menu("GIVEN", ["radius", "diameter", "circumference", "area"])
  if k == 0:
    raise C.Back()
  C.hdr("Circle")
  v = num(["r", "d", "C", "A"][k - 1] + "=", 1)
  r = [v, v / 2, v / (2 * PI), math.sqrt(v / PI)][k - 1]
  if k == 3:
    P("r = C/(2π)")
  if k == 4:
    P("r = √(A/π)")
  show("r", r)
  show("d = 2r", 2 * r)
  show("C = 2πr", 2 * PI * r)
  show("A = πr²", PI * r * r)


def c_arc():
  r = num("radius=", 1)
  if C.DEG:
    t = num("central angle (deg)=")
    f = t / 360
    P("Arc = (θ/360)·2πr")
    P("Sector = (θ/360)·πr²")
  else:
    t = num("central angle (rad)=")
    f = t / (2 * PI)
    P("Arc = rθ, Sector = ½r²θ")
  show("fraction of circle", f)
  show("Arc length", f * 2 * PI * r)
  show("Sector area", f * PI * r * r)
  show("Chord 2r·sin(θ/2)", 2 * r * math.sin(f * PI))


def c_ang():
  P("Central angle = arc measure")
  P("Inscribed angle = ½ arc")
  k = C.menu("GIVEN", ["central angle", "inscribed angle",
                       "arc measure", "2 chords inside",
                       "2 secants outside"])
  if k == 0:
    raise C.Back()
  C.hdr("Angles")
  if k <= 3:
    v = num("value (deg)=")
    arc = [v, 2 * v, v][k - 1]
    show("Arc (deg)", arc)
    show("Central angle", arc)
    show("Inscribed angle", arc / 2)
    show("Arc in rad", arc * PI / 180)
    P("Inscribed in semicircle = 90°")
  elif k == 4:
    a, b = nums("intercepted arcs a,b=", 2)
    P("Angle = (a + b)/2")
    show("Angle", (a + b) / 2)
  else:
    a, b = nums("far arc, near arc=", 2)
    P("Angle = (far - near)/2")
    show("Angle", (a - b) / 2)


def c_tan():
  P("Tangent ⊥ radius at the point")
  k = C.menu("FIND", ["tangent length", "distance to ctr",
                      "radius"])
  if k == 0:
    raise C.Back()
  C.hdr("Tangent")
  P("t² + r² = d² (right triangle)")
  if k == 1:
    r = num("radius=", 1)
    d = num("dist. point->center=", 1)
    if d <= r:
      C.err("point must be outside")
      return
    show("t = √(d²-r²)", math.sqrt(d * d - r * r))
  elif k == 2:
    r = num("radius=", 1)
    t = num("tangent length=", 1)
    show("d = √(t²+r²)", math.sqrt(t * t + r * r))
  else:
    t = num("tangent length=", 1)
    d = num("dist. point->center=", 1)
    if d <= t:
      C.err("need d > t")
      return
    show("r = √(d²-t²)", math.sqrt(d * d - t * t))
  P("2 tangents from a point are equal")


def equation(h, k, r2):
  def term(v, c):
    if c == 0:
      return v + "²"
    return "(" + v + (" - " if c > 0 else " + ") + coef(abs(c)) + ")²"
  P("Standard: (x-h)²+(y-k)²=r²")
  P(" " + term("x", h) + " + " + term("y", k) + " = " + coef(r2))
  D, E, F = -2 * h, -2 * k, h * h + k * k - r2
  s = "x² + y²"
  for c, v in ((D, "x"), (E, "y"), (F, "")):
    if c:
      s += (" + " if c > 0 else " - ") + coef(abs(c)) + v
  P("General: " + s + " = 0")


def c_eq():
  h, k = nums("center h,k=", 2)
  r = num("radius=", 1)
  equation(h, k, r * r)


def ceq(r):
  # center & radius from an equation RPN in x,y.
  # returns True when it was a circle (or degenerate)
  def F(x, y):
    return ev(r, {"x": x, "y": y})
  try:
    f0 = F(0, 0)
    a = (F(1, 0) + F(-1, 0)) / 2 - f0
    D = (F(1, 0) - F(-1, 0)) / 2
    b = (F(0, 1) + F(0, -1)) / 2 - f0
    E = (F(0, 1) - F(0, -1)) / 2
  except Exception:
    return False
  for x, y in ((0.7, -1.3), (2.1, 1.9), (-3.3, 0.4)):
    try:
      if abs(a * x * x + b * y * y + D * x + E * y + f0 - F(x, y)) > 1e-8 * (1 + abs(F(x, y))):
        return False
    except Exception:
      return False
  if abs(a) < 1e-12 or abs(a - b) > 1e-9 * abs(a):
    if a and b and a * b > 0:
      P("x², y² coefs differ: ellipse")
    return False
  D, E, F0 = snap(D / a), snap(E / a), snap(f0 / a)
  if a != 1:
    P("Divide by " + coef(a) + " (coef of x²):")
  s = "x² + y²"
  for c, v in ((D, "x"), (E, "y"), (F0, "")):
    if c:
      s += (" + " if c > 0 else " - ") + coef(abs(c)) + v
  P(s + " = 0")
  h, k = -D / 2, -E / 2
  r2 = h * h + k * k - F0
  P("Complete the square:")
  P(" add (D/2)²=" + coef(h * h) + ", (E/2)²=" + coef(k * k))
  P("Center (h,k) = (" + coef(h) + ", " + coef(k) + ")")
  P("r² = h² + k² - F = " + coef(r2))
  if r2 < -1e-12:
    P("r² < 0: NO real circle")
  elif abs(r2) <= 1e-12:
    P("r = 0: a single point")
  else:
    show("r", math.sqrt(r2))
    show("d", 2 * math.sqrt(r2))
    show("C", 2 * PI * math.sqrt(r2))
    show("A", PI * r2)
  return True


def c_find():
  P("e.g. x^2+y^2-6x+4y-12=0")
  P("or (x-1)^2+(y+2)^2=9")
  L, R = lhs(ask("Eq: "))
  if not ceq(diff(L, R)):
    C.err("not a circle equation")


def c_pts():
  k = C.menu("FROM", ["center + point", "diameter ends"])
  if k == 0:
    raise C.Back()
  C.hdr("Circle")
  x1, y1 = nums("x1,y1=", 2)
  x2, y2 = nums("x2,y2=", 2)
  if k == 1:
    h, kk = x1, y1
    P("r = distance center->point")
  else:
    h, kk = (x1 + x2) / 2, (y1 + y2) / 2
    P("Center = midpoint")
    P("r = half the diameter")
  r2 = (x2 - h) ** 2 + (y2 - kk) ** 2
  show("r", math.sqrt(r2))
  equation(h, kk, r2)


def c_pos():
  h, k = nums("center h,k=", 2)
  r = num("radius=", 1)
  x, y = nums("point x,y=", 2)
  d2 = (x - h) ** 2 + (y - k) ** 2
  P("d² = (x-h)²+(y-k)² = " + coef(d2))
  P("r² = " + coef(r * r))
  P("Point is " + ("ON" if abs(d2 - r * r) < 1e-9 else
                   "INSIDE" if d2 < r * r else "OUTSIDE") + " the circle")


def c_chord():
  r = num("radius=", 1)
  d = num("dist. center->chord=")
  if d > r:
    C.err("d must be <= r")
    return
  P("Half chord = √(r²-d²)")
  show("Chord", 2 * math.sqrt(r * r - d * d))
  P("⊥ from center bisects chord")


def c_form():
  k = C.menu("FIND UNKNOWN", ["Arc (deg)", "Sector (deg)",
                              "Arc (rad)", "Sector (rad)"])
  if k == 0:
    raise C.Back()
  C.hdr("Formula")
  F = (("L=t/360*2pi*r", [("L", "arc length"), ("t", "angle deg"), ("r", "radius")]),
       ("S=t/360*pi*r^2", [("S", "sector area"), ("t", "angle deg"), ("r", "radius")]),
       ("L=r*t", [("L", "arc length"), ("r", "radius"), ("t", "angle rad")]),
       ("S=r^2t/2", [("S", "sector area"), ("r", "radius"), ("t", "angle rad")]))
  fsolve(F[k - 1][0], F[k - 1][1])


def run():
  C.loop("CIRCLES", ["r,d,C,A", "Arc & sector", "Angles",
                     "Tangents", "Eq from center", "Center/radius",
                     "From points", "Point inside?", "Chord",
                     "Find unknown"],
         [c_any, c_arc, c_ang, c_tan, c_eq, c_find, c_pts, c_pos,
          c_chord, c_form])
