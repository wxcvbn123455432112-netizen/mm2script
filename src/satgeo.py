# satgeo.py - 6. GEOMETRY
# area/perimeter of plane figures, polygon angles, volume
# and surface area of solids, Pythagorean theorem, similar
# figures & scale factors, angle facts, formula solver.
import math
import satcore as C
from satcore import P, ask, num, nums, show, fmt, ex
from satnum import fsolve

PI = math.pi


def g_tri():
  k = C.menu("TRIANGLE", ["base & height", "3 sides (SSS)",
                          "2 sides+angle", "Equilateral"])
  if k == 0:
    raise C.Back()
  C.hdr("Triangle")
  if k == 1:
    b = num("base=", 1)
    h = num("height=", 1)
    P("A = (1/2)bh")
    show("A", b * h / 2)
  elif k == 2:
    a, b, c = nums("a,b,c=", 3)
    s3(a, b, c)
  elif k == 3:
    a, b = nums("sides a,b=", 2)
    t = num("angle C" + ("(deg)=" if C.DEG else "(rad)="))
    tr = C.deg2rad(t)
    c = math.sqrt(a * a + b * b - 2 * a * b * math.cos(tr))
    P("A = (1/2)ab sin C")
    show("A", a * b * math.sin(tr) / 2)
    P("c² = a²+b²-2ab cos C")
    show("c", c)
    show("Perimeter", a + b + c)
  else:
    s = num("side=", 1)
    P("A = (√3/4)s², h = (√3/2)s")
    show("A", math.sqrt(3) / 4 * s * s)
    show("h", math.sqrt(3) / 2 * s)
    show("P", 3 * s)
    P("Each angle = 60°")


def s3(a, b, c):
  x = sorted([a, b, c])
  if x[0] <= 0 or x[0] + x[1] <= x[2]:
    P("NOT a triangle:")
    P("need sum of 2 sides > 3rd")
    return
  s = (a + b + c) / 2
  show("Perimeter", 2 * s)
  P("Heron: A = √(s(s-a)(s-b)(s-c))")
  show("A", math.sqrt(s * (s - a) * (s - b) * (s - c)))
  for p, q, r, n in ((b, c, a, "A"), (a, c, b, "B"), (a, b, c, "C")):
    t = math.acos(max(-1, min(1, (p * p + q * q - r * r) / (2 * p * q))))
    P(n + " = " + fmt(t * 180 / PI) + "° (opp " + fmt(r) + ")")
  d = x[0] ** 2 + x[1] ** 2 - x[2] ** 2
  P(("RIGHT" if abs(d) < 1e-9 * x[2] ** 2 else "ACUTE" if d > 0 else "OBTUSE") +
    " triangle (a²+b² vs c²)")
  P("Equilateral" if a == b == c else "Isosceles" if a == b or b == c or a == c
    else "Scalene")


def g_rect():
  l = num("length=", 1)
  w = num("width=", 1)
  P("A = lw, P = 2l+2w")
  show("A", l * w)
  show("P", 2 * (l + w))
  P("Diagonal = √(l²+w²)")
  show("d", math.sqrt(l * l + w * w))


def g_sq():
  s = num("side=", 1)
  P("A = s², P = 4s, d = s√2")
  show("A", s * s)
  show("P", 4 * s)
  show("d", s * math.sqrt(2))


def g_par():
  b = num("base=", 1)
  h = num("height=", 1)
  P("A = bh")
  show("A", b * h)
  try:
    s = num("side (EXE skip)=", 1)
    show("P = 2(b+s)", 2 * (b + s))
  except C.Back:
    pass


def g_trap():
  a, b = nums("bases b1,b2=", 2)
  h = num("height=", 1)
  P("A = (1/2)(b1+b2)h")
  show("A", (a + b) * h / 2)
  P("Midsegment = (b1+b2)/2")
  show("m", (a + b) / 2)


def g_rhom():
  p, q = nums("diagonals d1,d2=", 2)
  P("A = (d1*d2)/2")
  show("A", p * q / 2)
  P("Side = √((d1/2)²+(d2/2)²)")
  s = math.sqrt(p * p + q * q) / 2
  show("s", s)
  show("P = 4s", 4 * s)


def g_poly():
  P("Enter n, or 0 to find n")
  n = num("sides n=")
  if n == 0:
    k = C.menu("FIND n FROM", ["Interior angle", "Exterior angle",
                               "Interior sum"])
    if k == 0:
      raise C.Back()
    v = num("value (deg)=", 1)
    if k == 1:
      if v >= 180:
        C.err("must be < 180")
        return
      n = 360 / (180 - v)
      P("n = 360/(180 - interior)")
    elif k == 2:
      n = 360 / v
      P("n = 360/exterior")
    else:
      n = v / 180 + 2
      P("n = sum/180 + 2")
    show("n", n)
    if not C.isint(n):
      P("(not a whole number: no")
      P(" such regular polygon)")
      return
  n = int(round(n))
  if n < 3:
    C.err("n >= 3")
    return
  P("Interior sum = (n-2)*180")
  show("  sum", (n - 2) * 180)
  P("Each interior (regular)")
  show("  =(n-2)180/n", (n - 2) * 180 / n)
  P("Exterior sum = 360°")
  show("Each exterior = 360/n", 360 / n)
  show("Diagonals n(n-3)/2", n * (n - 3) / 2)
  try:
    s = num("side length (EXE skip)=", 1)
  except C.Back:
    return
  show("Perimeter", n * s)
  a = s / (2 * math.tan(PI / n))
  show("Apothem", a)
  P("A = (1/2)*apothem*perimeter")
  show("A", n * s * a / 2)


def g_circ():
  r = num("radius=", 1)
  P("C = 2πr, A = πr²")
  show("d", 2 * r)
  show("C", 2 * PI * r)
  show("A", PI * r * r)


def g_cube():
  s = num("edge=", 1)
  P("V = s³, SA = 6s²")
  show("V", s ** 3)
  show("SA", 6 * s * s)
  P("Space diag = s√3")
  show("d", s * math.sqrt(3))


def g_prism():
  l, w, h = nums("l,w,h=", 3)
  P("V = lwh")
  show("V", l * w * h)
  P("SA = 2(lw+lh+wh)")
  show("SA", 2 * (l * w + l * h + w * h))
  P("Diag = √(l²+w²+h²)")
  show("d", math.sqrt(l * l + w * w + h * h))


def g_cyl():
  r = num("radius=", 1)
  h = num("height=", 1)
  P("V = πr²h")
  show("V", PI * r * r * h)
  P("SA = 2πr² + 2πrh")
  show("SA", 2 * PI * r * r + 2 * PI * r * h)
  show("Lateral 2πrh", 2 * PI * r * h)


def g_cone():
  r = num("radius=", 1)
  h = num("height=", 1)
  l = math.sqrt(r * r + h * h)
  P("V = (1/3)πr²h")
  show("V", PI * r * r * h / 3)
  P("slant l = √(r²+h²)")
  show("l", l)
  P("SA = πr² + πrl")
  show("SA", PI * r * r + PI * r * l)


def g_sph():
  r = num("radius=", 1)
  P("V = (4/3)πr³")
  show("V", 4 / 3 * PI * r ** 3)
  P("SA = 4πr²")
  show("SA", 4 * PI * r * r)


def g_pyr():
  l, w, h = nums("base l,w, height h=", 3)
  P("V = (1/3)lwh")
  show("V", l * w * h / 3)
  if l == w:
    sl = math.sqrt(h * h + (l / 2) ** 2)
    P("Square base: slant height")
    show("  √(h²+(s/2)²)", sl)
    show("SA = s²+2s*slant", l * l + 2 * l * sl)


def g_pyth():
  P("Legs a,b, hypotenuse c")
  P("Type ? for unknown")
  v = []
  for n in "abc":
    s = ask(n + "=")
    v.append(None if s == "?" else C.val(s))
  a, b, c = v
  P("a² + b² = c²")
  if c is None and a and b:
    P("c = √(" + fmt(a) + "²+" + fmt(b) + "²) = √" + fmt(a * a + b * b))
    c = math.sqrt(a * a + b * b)
    show("c", c)
  elif a is None and b and c:
    if c <= b:
      C.err("c must be largest")
      return
    P("a = √(c²-b²) = √" + fmt(c * c - b * b))
    a = math.sqrt(c * c - b * b)
    show("a", a)
  elif b is None and a and c:
    if c <= a:
      C.err("c must be largest")
      return
    P("b = √(c²-a²) = √" + fmt(c * c - a * a))
    b = math.sqrt(c * c - a * a)
    show("b", b)
  elif None not in v:
    s3(a, b, c)
    return
  else:
    C.err("exactly one ?")
    return
  for t in ((3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)):
    k = c / t[2]
    if abs(a - k * t[0]) < 1e-9 and abs(b - k * t[1]) < 1e-9 or \
       abs(b - k * t[0]) < 1e-9 and abs(a - k * t[1]) < 1e-9:
      P("Triple: %d-%d-%d times " % t + fmt(k))


def g_sim():
  P("Corresponding sides:")
  a = num("side in fig 1=", 1)
  b = num("side in fig 2=", 1)
  k = b / a
  P("Scale factor k = s2/s1")
  P("k = " + C.ratio(b, a))
  P("Lengths × k, Areas × k²,")
  P("Volumes × k³")
  show("k²", k * k)
  show("k³", k ** 3)
  while True:
    P("Convert value (EXE=end)")
    s = input("type L/A/V,value: ").strip()
    if not s:
      return
    try:
      t, v = s.split(",")
      e = {"L": 1, "A": 2, "V": 3}[t.strip().upper()]
      v = C.val(v)
      show(" fig1->fig2", v * k ** e)
      show(" fig2->fig1", v / k ** e)
    except Exception:
      C.err("e.g. A,20")


def g_ang():
  a = num("angle (deg)=")
  if 0 < a < 90:
    show("Complement 90-a", 90 - a)
  if 0 < a < 180:
    show("Supplement 180-a", 180 - a)
  P("Vertical angle = " + fmt(a))
  P("Parallel lines + transversal:")
  P(" corresponding/alt. = " + fmt(a))
  P(" same-side interior = " + fmt(180 - a))
  try:
    b = num("2nd triangle angle=")
    show("3rd angle 180-a-b", 180 - a - b)
    show("Exterior (=a+b)", a + b)
  except C.Back:
    pass


FORM = (("Rectangle A", "A=lw", [("A", "area"), ("l", "length"), ("w", "width")]),
        ("Triangle A", "A=bh/2", [("A", "area"), ("b", "base"), ("h", "height")]),
        ("Trapezoid A", "A=(a+b)h/2", [("A", "area"), ("a", "base1"), ("b", "base2"), ("h", "height")]),
        ("Circle A", "A=pi*r^2", [("A", "area"), ("r", "radius")]),
        ("Circumference", "C=2pi*r", [("C", "circumf."), ("r", "radius")]),
        ("Box V", "V=lwh", [("V", "volume"), ("l", "length"), ("w", "width"), ("h", "height")]),
        ("Cylinder V", "V=pi*r^2h", [("V", "volume"), ("r", "radius"), ("h", "height")]),
        ("Cone V", "V=pi*r^2h/3", [("V", "volume"), ("r", "radius"), ("h", "height")]),
        ("Sphere V", "V=4/3pi*r^3", [("V", "volume"), ("r", "radius")]),
        ("Sphere SA", "S=4pi*r^2", [("S", "surface"), ("r", "radius")]),
        ("Pyramid V", "V=lwh/3", [("V", "volume"), ("l", "length"), ("w", "width"), ("h", "height")]),
        ("Cube V", "V=s^3", [("V", "volume"), ("s", "edge")]),
        ("Pythagoras", "c^2=a^2+b^2", [("c", "hypot."), ("a", "leg"), ("b", "leg")]),
        ("Cyl. SA", "S=2pi*r^2+2pi*r*h", [("S", "surface"), ("r", "radius"), ("h", "height")]))


def g_form():
  k = C.menu("FIND UNKNOWN", [f[0] for f in FORM])
  if k == 0:
    raise C.Back()
  C.hdr(FORM[k - 1][0])
  fsolve(FORM[k - 1][1], FORM[k - 1][2])


def run():
  C.loop("GEOMETRY", ["Triangle", "Rectangle", "Square",
                      "Parallelogram", "Trapezoid", "Rhombus",
                      "Polygons", "Circle", "Cube",
                      "Rect prism", "Cylinder", "Cone", "Sphere",
                      "Pyramid", "Pythagorean", "Similar fig",
                      "Angles", "Find unknown"],
         [g_tri, g_rect, g_sq, g_par, g_trap, g_rhom, g_poly, g_circ,
          g_cube, g_prism, g_cyl, g_cone, g_sph, g_pyr, g_pyth, g_sim,
          g_ang, g_form])
