# satunit.py - 12. UNIT CONVERSIONS
# length, area, volume, liquid, mass, time, speed,
# temperature, plus a dimensional-analysis chain.
import satcore as C
from satcore import P, ask, num, show, fmt

# unit: factor to the base unit (m, kg, s, L, m/s)
CAT = (("Length", "mm .001 cm .01 m 1 km 1000 in .0254 ft .3048 yd .9144 mi 1609.344"),
       ("Area", "mm2 1e-6 cm2 1e-4 m2 1 km2 1e6 in2 6.4516e-4 ft2 .09290304 yd2 .83612736 acre 4046.8564224 mi2 2589988.110336"),
       ("Volume", "mL .001 L 1 cm3 .001 m3 1000 in3 .016387064 ft3 28.316846592 tsp .00492892159375 tbsp .01478676478125 floz .0295735295625 cup .2365882365 pt .473176473 qt .946352946 gal 3.785411784"),
       ("Mass", "mg 1e-6 g .001 kg 1 t 1000 oz .028349523125 lb .45359237 ton 907.18474"),
       ("Time", "s 1 min 60 h 3600 day 86400 week 604800 yr 31536000"),
       ("Speed", "m/s 1 km/h .2777777777777778 mph .44704 ft/s .3048 knot .5144444444444444"))


def conv(k):
  w = CAT[k][1].split()
  U = [w[i] for i in range(0, len(w), 2)]
  F = [float(w[i]) for i in range(1, len(w), 2)]
  P(" ".join(U))
  a = ask("from unit: ")
  b = ask("to unit: ")
  if a not in U or b not in U:
    C.err("unknown unit")
    return
  x = num("value=")
  fa, fb = F[U.index(a)], F[U.index(b)]
  P("× (" + fmt(fa) + "/" + fmt(fb) + ")")
  show(fmt(x) + " " + a, x * fa / fb)
  P("1 " + a + " = " + fmt(fa / fb) + " " + b)


def temp():
  k = C.menu("TEMP", ["C -> F", "F -> C", "C -> K", "K -> C"])
  if k == 0:
    raise C.Back()
  C.hdr("Temperature")
  x = num("value=")
  if k == 1:
    P("F = 9/5·C + 32")
    show("F", x * 9 / 5 + 32)
  elif k == 2:
    P("C = 5/9·(F - 32)")
    show("C", (x - 32) * 5 / 9)
  elif k == 3:
    P("K = C + 273.15")
    show("K", x + 273.15)
  else:
    show("C = K - 273.15", x - 273.15)


def chain():
  P("Dimensional analysis:")
  P("start × (a/b) × (c/d) ...")
  x = num("start value=")
  s = fmt(x)
  while True:
    t = input("factor num/den (EXE=end): ").strip()
    if not t:
      break
    try:
      a, b = t.split("/") if "/" in t else (t, "1")
      x = x * C.val(a) / C.val(b)
      s += " × " + a + "/" + b
    except Exception:
      C.err("e.g. 60/1 or 1/12")
  P(s)
  show("Result", x)


def run():
  names = [c[0] for c in CAT] + ["Temperature", "Chain (DA)"]

  def mk(i):
    return lambda: conv(i)
  C.loop("UNITS", names, [mk(i) for i in range(len(CAT))] + [temp, chain])
