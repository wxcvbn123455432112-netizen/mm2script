# satpct.py - 11. PERCENTAGES, RATIOS & PROPORTIONS
# percent of, what percent, percent change, increase /
# decrease, original value, discount + tax, successive
# changes, ratios, proportions, unit rates, speed-distance-
# time, direct & inverse variation, simple interest.
import satcore as C
from satcore import P, ask, num, nums, show, fmt, ex, ratio, gcd, frac


def q_of():
  p = num("percent p=")
  x = num("of number=")
  P("p% of x = (p/100)·x")
  show("Result", p / 100 * x)


def q_what():
  a = num("part=")
  b = num("whole=")
  if b == 0:
    C.err("whole = 0")
    return
  P("% = part/whole × 100")
  show("Percent", a / b * 100)
  P("(as fraction " + ratio(a, b) + ")")


def q_change():
  a = num("original=")
  b = num("new=")
  if a == 0:
    C.err("original = 0")
    return
  P("% change = (new-old)/old×100")
  c = (b - a) / a * 100
  show(("Increase" if c >= 0 else "Decrease") + " %", abs(c))
  show("Multiplier new/old", b / a)


def q_apply():
  x = num("original=")
  p = num("percent (+ up, - down)=")
  m = 1 + p / 100
  P("new = old × (1 + p/100)")
  P("multiplier = " + fmt(m))
  show("New value", x * m)


def q_orig():
  y = num("value after change=")
  p = num("percent (+ up, - down)=")
  m = 1 + p / 100
  if m == 0:
    C.err("100% decrease")
    return
  P("original = new / (1 + p/100)")
  show("Original", y / m)


def q_shop():
  x = num("price=")
  d = num("discount %=")
  t = num("tax % (0 if none)=")
  a = x * (1 - d / 100)
  P("After discount: ×" + fmt(1 - d / 100))
  show("  ", a)
  show("Discount amount", x - a)
  b = a * (1 + t / 100)
  P("After tax: ×" + fmt(1 + t / 100))
  show("Final", b)
  show("Net change %", (b / x - 1) * 100)


def q_succ():
  P("Successive % changes")
  l = nums("percents (+/-) e.g. 20,-10=")
  m = 1
  for p in l:
    m *= 1 + p / 100
  P("Multiply: " + " × ".join([fmt(1 + p / 100) for p in l]))
  show("Total multiplier", m)
  show(("Net increase" if m >= 1 else "Net decrease") + " %", abs(m - 1) * 100)
  P("(NOT the sum of percents)")


def q_ratio():
  l = nums("ratio a,b(,c..)=")
  f = [frac(x, 1000) for x in l]
  if None in f:
    P("Ratio ≈ " + ":".join([fmt(x / l[0]) for x in l]))
  else:
    # scale to integers then reduce
    L = 1
    for p, q in f:
      L = L * q // gcd(L, q)
    ints = [p * (L // q) for p, q in f]
    g = 0
    for v in ints:
      g = gcd(g, v)
    P("Simplest: " + ":".join([str(v // g) for v in ints]))
  s = sum(l)
  P("Fractions of total:")
  P("  " + ", ".join([ratio(x, s).split(" ")[0] for x in l]))
  try:
    t = num("Split a total (EXE skip)=")
  except C.Back:
    return
  P("part = total × a/(sum)")
  for x in l:
    show("  part", t * x / s)


def q_prop():
  P("a/b = c/d  (use ? once)")
  v = []
  for n in "abcd":
    s = ask(n + "=")
    v.append(None if s == "?" else C.val(s))
  if v.count(None) != 1:
    C.err("exactly one ?")
    return
  a, b, c, d = v
  P("Cross-multiply: a·d = b·c")
  if a is None:
    show("a = b·c/d", b * c / d)
  elif b is None:
    show("b = a·d/c", a * d / c)
  elif c is None:
    show("c = a·d/b", a * d / b)
  else:
    show("d = b·c/a", b * c / a)


def q_rate():
  a = num("amount (e.g. cost)=")
  b = num("per units (e.g. items)=", 1)
  P("Unit rate = amount/units")
  show("Rate", a / b)
  try:
    n = num("For how many units? ")
    show("Total", a / b * n)
  except C.Back:
    pass


def q_sdt():
  P("d = r·t ; ? for unknown")
  v = []
  for n in ("d distance", "r rate", "t time"):
    s = ask(n + "=")
    v.append(None if s == "?" else C.val(s))
  d, r, t = v
  if d is None and r is not None and t is not None:
    show("d = r·t", r * t)
  elif r is None and d is not None and t:
    show("r = d/t", d / t)
  elif t is None and d is not None and r:
    show("t = d/r", d / r)
  else:
    C.err("exactly one ?")
    return
  P("Avg speed = total d / total t")


def q_var():
  k = C.menu("VARIATION", ["Direct y=kx", "Inverse y=k/x",
                           "y=kx²", "Joint y=kxz"])
  if k == 0:
    raise C.Back()
  C.hdr("Variation")
  x1, y1 = nums("known x,y=", 2)
  z1 = num("known z=") if k == 4 else 1
  if k == 1:
    K = y1 / x1
    f = lambda x, z: K * x
  elif k == 2:
    K = y1 * x1
    f = lambda x, z: K / x
  elif k == 3:
    K = y1 / x1 ** 2
    f = lambda x, z: K * x * x
  else:
    K = y1 / (x1 * z1)
    f = lambda x, z: K * x * z
  P(["y = kx", "y = k/x", "y = kx²", "y = kxz"][k - 1])
  show("k", K)
  x2 = num("new x=")
  z2 = num("new z=") if k == 4 else 1
  show("new y", f(x2, z2))
  try:
    y = num("or find x for y (EXE skip)=")
    if k == 1:
      show("x = y/k", y / K)
    elif k == 2:
      show("x = k/y", K / y)
    elif k == 3:
      show("x = √(y/k)", (y / K) ** 0.5)
  except C.Back:
    pass


def q_int():
  P("Simple interest I = Prt")
  p = num("principal P=")
  r = num("rate % per year=")
  t = num("years t=")
  i = p * r / 100 * t
  show("Interest", i)
  show("Total", p + i)
  P("(Compound: menu 2 > Exp)")


def run():
  C.loop("PERCENT/RATIO", ["p% of x", "What percent", "% change",
                           "Increase/decr", "Original val",
                           "Discount+tax", "Successive %", "Ratios",
                           "Proportion", "Unit rate", "Speed d=rt",
                           "Variation", "Simple int."],
         [q_of, q_what, q_change, q_apply, q_orig, q_shop, q_succ,
          q_ratio, q_prop, q_rate, q_sdt, q_var, q_int])
